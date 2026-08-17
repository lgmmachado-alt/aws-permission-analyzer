from __future__ import annotations

from pathlib import Path
from shutil import copy2

from awspa.output.output_paths import OutputPaths

from .renderer import ReportRenderer
from .report_builder import ReportBuilder


class HTMLReport:

    def __init__(self):

        self.renderer = ReportRenderer()

        self.builder = ReportBuilder()

    # ---------------------------------------------------------

    def _copy_assets(
        self,
        paths: OutputPaths,
    ) -> None:

        assets_src = (
            Path(__file__).parent
            / "assets"
        )

        assets_dst = paths.assets

        assets_dst.mkdir(
            parents=True,
            exist_ok=True,
        )

        for filename in (
            "style.css",
            "app.js",
        ):

            source = assets_src / filename

            if source.exists():

                copy2(
                    source,
                    assets_dst / filename,
                )

    # ---------------------------------------------------------

    def save(
        self,
        identity,
        profile,
        analysis_days,
        cloudtrail_events,
        results,
        findings,
        governance,
        least_privilege,
        least_privilege_document,
        validation,
        paths: OutputPaths,
    ) -> None:

        paths.ensure()

        #
        # Assets
        #
        self._copy_assets(
            paths,
        )

        #
        # Build Context
        #
        context = self.builder.build(
            identity=identity,
            profile=profile,
            analysis_days=analysis_days,
            cloudtrail_events=cloudtrail_events,
            results=results,
            findings=findings,
            governance=governance,
            least_privilege=least_privilege,
            least_privilege_document=least_privilege_document,
            validation=validation,
        )

        #
        # Render HTML
        #
        html = self.renderer.render(
            "report.html",
            **context,
        )

        #
        # Save
        #
        paths.report.write_text(
            html,
            encoding="utf-8",
        )

        print()

        print("=" * 70)
        print("HTML report generated")
        print(paths.report)
        print("Assets copied")
        print(paths.assets)
        print("=" * 70)
