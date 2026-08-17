from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field


@dataclass(slots=True)
class ChartData:

    labels: list[str] = field(default_factory=list)

    values: list[int] = field(default_factory=list)


@dataclass(slots=True)
class DashboardAnalytics:

    #
    # KPIs
    #
    granted: int = 0
    used: int = 0
    unused: int = 0

    high_risk: int = 0
    medium_risk: int = 0
    low_risk: int = 0

    #
    # Charts
    #
    used_vs_unused: ChartData = field(
        default_factory=ChartData
    )

    risk_distribution: ChartData = field(
        default_factory=ChartData
    )

    top_services: ChartData = field(
        default_factory=ChartData
    )

    timeline: ChartData = field(
        default_factory=ChartData
    )


# ======================================================================


class AnalyticsEngine:

    # ---------------------------------------------------------

    def evaluate(
        self,
        results,
    ) -> DashboardAnalytics:

        analytics = DashboardAnalytics()

        service_counter = Counter()
        timeline_counter = Counter()

        analytics.granted = len(results)

        for result in results:

            #
            # Used / Unused
            #
            if result.usage.used:

                analytics.used += 1

            else:

                analytics.unused += 1

            #
            # Risk
            #
            score = getattr(
                result.risk,
                "score",
                0,
            )

            if score >= 80:

                analytics.high_risk += 1

            elif score >= 50:

                analytics.medium_risk += 1

            else:

                analytics.low_risk += 1

            #
            # Top Services
            #
            action = result.permission.action

            if ":" in action:

                service = action.split(
                    ":",
                    1,
                )[0]

                service_counter[service] += 1

            #
            # Timeline
            #
            if result.usage.last_used:

                day = result.usage.last_used.strftime(
                    "%Y-%m-%d"
                )

                timeline_counter[day] += (
                    result.usage.event_count
                )

        #
        # Used x Unused
        #
        analytics.used_vs_unused = ChartData(

            labels=[

                "Used",

                "Unused",

            ],

            values=[

                analytics.used,

                analytics.unused,

            ],

        )

        #
        # Risk Distribution
        #
        analytics.risk_distribution = ChartData(

            labels=[

                "High",

                "Medium",

                "Low",

            ],

            values=[

                analytics.high_risk,

                analytics.medium_risk,

                analytics.low_risk,

            ],

        )

        #
        # Top Services
        #
        services = service_counter.most_common(10)

        analytics.top_services = ChartData(

            labels=[

                service

                for service, _ in services

            ],

            values=[

                total

                for _, total in services

            ],

        )

        #
        # Timeline
        #
        timeline = sorted(

            timeline_counter.items()

        )

        analytics.timeline = ChartData(

            labels=[

                day

                for day, _ in timeline

            ],

            values=[

                total

                for _, total in timeline

            ],

        )

        return analytics
