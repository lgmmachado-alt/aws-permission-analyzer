from awspa.benchmark import Benchmark
from awspa.finding import FindingEngine
from awspa.iam_identity_service import IAMIdentityService
from awspa.iam_policy_service import IAMPolicyService
from awspa.diagnostics.diagnostic_pipeline import DiagnosticPipeline
from awspa.permission_engine import PermissionEngine
from awspa.iam_session import IAMSession
from awspa.cloudtrail_session import CloudTrailSession
from awspa.cloudtrail.service import CloudTrailService
from awspa.report.html_report import HTMLReport
from awspa.governance import GovernanceAnalyzer
from awspa.report.console_report import ConsoleReport
from awspa.recommendations.pipeline import RecommendationPipeline
from awspa.output.json_writer import JsonWriter
from awspa.output.pipeline import OutputPipeline
from awspa.validator.aws_analyzer_client import AWSAnalyzerClient
from awspa.validator.pipeline import ValidationPipeline
from awspa.report.validation_console import ValidationConsole
from awspa.utils.debug import Debug
from awspa.output.output_paths import OutputPaths

import awspa
import inspect

print("=" * 80)
print("AWSPA MODULE:", inspect.getfile(awspa))
print("=" * 80)

Debug.enabled = True



VERSION = "2.2.0"


class Analyzer:
    def __init__(self, profile: str):
        self.profile = profile
        #
        # Benchmark
        #
        self.benchmark = Benchmark()

        #
        # Sessão IAM
        #
        self.iam_session = IAMSession(self.profile)

        self.aws_analyzer_client = AWSAnalyzerClient(
            self.iam_session.session
        )

        self.validation_pipeline = ValidationPipeline(
            aws_client=self.aws_analyzer_client
        )

        #
        # Sessão CloudTrail
        #
        self.cloudtrail_session = CloudTrailSession()

        #
        # Serviços
        #
        self.iam_identity = IAMIdentityService(
            self.iam_session
        )

        self.iam_policy = IAMPolicyService(
            self.iam_session
        )

        self.cloudtrail = CloudTrailService(
            self.cloudtrail_session
        )

        self.engine = PermissionEngine()
        self.governance = GovernanceAnalyzer()
        self.report = HTMLReport()
        self.console = ConsoleReport()


        self.finding_engine = FindingEngine()


        self.recommendation_pipeline = RecommendationPipeline()
        self.output_pipeline = OutputPipeline(
            validator_pipeline=self.validation_pipeline,
        )
        self.json_writer = JsonWriter()
        self.diagnostic_pipeline = DiagnosticPipeline()

    # ---------------------------------------------------------

    def run(self, username: str):
        self.benchmark.start("TOTAL")

        print("=" * 70)
        print("AWS Permission Analyzer")
        print(f"Version {VERSION}")
        print("=" * 70)
        print()

        #
        # IAM Identity
        #
        print("Loading IAM identity...\n")

        self.benchmark.start("IAM Identity")

        identity = self.iam_identity.get_identity(
            username
        )

        self.benchmark.stop("IAM Identity")

        if identity is None:
            print("Identity not found.")
            self.benchmark.stop("TOTAL")
            self.benchmark.print()
            return

        self.iam_identity.print(identity)

        #
        # IAM Policies
        #
        print("Loading IAM permissions...")

        self.benchmark.start("IAM Policies")

        permissions = self.iam_policy.get_permissions(
            username
        )

        self.benchmark.stop("IAM Policies")

        print(
            f"Granted permissions : {len(permissions)}"
        )

        #
        # CloudTrail
        #
        print("\nLoading CloudTrail events...\n")

        #
        # Analysis Window
        #
        analysis_days = 30

        self.benchmark.start("CloudTrail")

        events = list(
            self.cloudtrail.read(
                account=identity.account_id,
                identity=identity,
                days=analysis_days,
            )
        )

        self.benchmark.stop("CloudTrail")

        print(
            f"CloudTrail events : {len(events)}"
        )

        #
        # Risk Engine
        #
        print("\nRunning Risk Engine...\n")

        self.benchmark.start("Risk Engine")

        results = self.engine.evaluate(
            permissions=permissions,
            events=events,
        )

        #
        # Recommendation Engine V2
        #

        recommendation = (
            self.recommendation_pipeline.build(
                results
            )
        )

        result = self.output_pipeline.build(
            recommendation,
        )
        policy = result.policy
        document = result.document
        validation = result.validation

        #
        # Sempre grava a política gerada
        #
        paths = OutputPaths(
            account_id=identity.account_id or "unknown-account",
            identity=identity.display_name,
        )

        self.json_writer.write(
            paths,
            result,
        )

        print()

        if (
            result.packed_documents is None
            or result.packed_documents.count == 1
        ):

            print(
                f"Recommendation Policy : {paths.single_policy}"
            )

        else:

            print(
                f"Recommendation Directory : {paths.directory}"
            )

        #
        # Exibe os resultados da validação
        #
        ValidationConsole().print(validation)

        #
        # Continua normalmente
        #

        policies = self.governance.analyze(results)

        findings = self.finding_engine.build(results)

        #
        # Diagnostics
        #
        self.diagnostic_pipeline.run(
            permissions=results,
            document=document,
        )

        self.console.print_findings(findings)

        #
        # Usa a política otimizada produzida pelo OutputPipeline
        #

        if (
            result.packed_documents is None
            or result.packed_documents.count == 1
        ):

            filename = str(
                paths.single_policy
            )

        else:

            filename = str(
                paths.directory
            )


        self.console.print_least_privilege(
            recommendation,
            results,
            filename,
        )

        if not recommendation.statements:

            print()
            print(
                "No granted permissions were observed "
                "during the selected CloudTrail period."
            )
            print(
                "The generated policy is intentionally empty."
            )
        self.console.print_used_permissions(
            results
        )

        self.benchmark.stop("Risk Engine")

        self.engine.print(results)

        self.console.print_governance(
            policies
        )

        #
        # CSV
        #
        self.benchmark.start("CSV Export")

        self.engine.export_csv(
            results,
            paths.csv,
        )

        self.benchmark.stop("CSV Export")

        #
        # HTML
        #
        self.benchmark.start("HTML Report")

        self.report.save(
            identity=identity,
            profile=self.profile,
            analysis_days=analysis_days,
            cloudtrail_events=len(events),
            results=results,
            findings=findings,
            governance=policies,
            least_privilege=recommendation,
            least_privilege_document=result.document,
            validation=result.validation,
            paths=paths,
        )

        self.benchmark.stop("HTML Report")

        self.benchmark.stop("TOTAL")

        #
        # Benchmark
        #
        self.benchmark.print()


# ----------------------------------------------------------------------


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="AWS Permission Analyzer"
    )

    parser.add_argument(
        "--identity",
        required=True,
        help="IAM Username",
    )

    parser.add_argument(
        "--profile",
        default="default",
        help="AWS CLI Profile",
    )

    args = parser.parse_args()

    Analyzer(
        args.profile,
    ).run(
        args.identity,
    )
