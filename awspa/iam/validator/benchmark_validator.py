from pathlib import Path
import json

from awspa.iam.validator.compatibility_validator import CompatibilityValidator


class BenchmarkRunner:
    """Executes all benchmark policies."""

    def __init__(self):
        self._validator = CompatibilityValidator()

    def run(self):

        benchmark_dir = Path(__file__).parent / "benchmark"

        total = 0
        passed = 0
        failed = 0

        print("=" * 80)
        print("AWS Permission Analyzer Benchmark")
        print("=" * 80)

        for policy_file in sorted(benchmark_dir.rglob("*.json")):

            with policy_file.open(encoding="utf-8") as fp:
                policy = json.load(fp)

            total += 1

            result = self._validator.validate(policy)

            status = "PASS" if result.valid else "FAIL"

            if result.valid:
                passed += 1
            else:
                failed += 1

            print(f"{status:5} {policy_file.relative_to(benchmark_dir)}")

            for issue in result.issues:
                print(f"      [{issue.severity}] {issue.code}")
                print(f"      {issue.message}")

            if result.issues:
                print()

        print("=" * 80)
        print(f"Policies : {total}")
        print(f"Passed   : {passed}")
        print(f"Failed   : {failed}")
        print("=" * 80)


def main():
    BenchmarkRunner().run()


if __name__ == "__main__":
    main()
