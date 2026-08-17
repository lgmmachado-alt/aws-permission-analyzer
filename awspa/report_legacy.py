"""
AWS Permission Analyzer

HTML Report
"""

from __future__ import annotations

from datetime import datetime
from html import escape
from pathlib import Path

from awspa.permission_models import PermissionResult


class HTMLReport:

    # ------------------------------------------------------------

    def save(
        self,
        results: list[PermissionResult],
        filename: str,
    ) -> None:

        output = Path(filename)

        output.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        granted = len(results)
        used = sum(1 for r in results if r.used)
        unused = granted - used

        reduction = (
            (unused / granted) * 100
            if granted
            else 0
)

        high = sum(1 for r in results if r.score >= 80)
        medium = sum(1 for r in results if 40 <= r.score < 80)
        low = sum(1 for r in results if r.score < 40)

        avg_score = (
            sum(r.score for r in results) / granted
            if granted
            else 0
        )

        rows = []

        for item in sorted(
            results,
            key=lambda x: (
                -x.score,
                x.action.lower(),
            ),
        ):

            last_used = "-"

            if item.last_used:
                last_used = item.last_used.strftime(
                    "%Y-%m-%d %H:%M:%S"
                )

            color = "#d9534f"

            if item.used:
                color = "#5cb85c"

            rows.append(
                f"""
<tr>
<td>{escape(item.action)}</td>
<td>{escape(item.resource)}</td>
<td>{escape(item.permission.effect)}</td>
<td style="color:{color};font-weight:bold">
{"YES" if item.used else "NO"}
</td>
<td>{item.event_count}</td>
<td>{escape(last_used)}</td>
<td>{escape(item.severity)}</td>
<td>{item.score}</td>
<td>{escape(item.recommendation)}</td>
<td>{escape(", ".join(item.policies))}</td>
</tr>
"""
            )

        html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">

<title>AWS Permission Analyzer</title>

<style>

body {{

font-family: Arial, Helvetica, sans-serif;

margin:40px;

background:#f4f4f4;

}}

h1{{margin-bottom:5px;}}

table{{
width:100%;
border-collapse:collapse;
background:white;
}}

th,td{{
border:1px solid #ddd;
padding:8px;
font-size:13px;
}}

th{{
background:#1f2937;
color:white;
}}

tr:nth-child(even){{
background:#fafafa;
}}

.card{{
display:inline-block;
margin:10px;
padding:20px;
background:white;
border-radius:8px;
min-width:180px;
box-shadow:0 2px 4px rgba(0,0,0,.15);
}}

.value{{
font-size:28px;
font-weight:bold;
}}

</style>

</head>

<body>

<h1>AWS Permission Analyzer</h1>

<p>Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>

<div class="dashboard">

    <div class="card">
        <div class="card-title">Granted Permissions</div>
        <div class="value">{granted}</div>
    </div>

    <div class="card">
        <div class="card-title">Used Permissions</div>
        <div class="value">{used}</div>
    </div>

    <div class="card">
        <div class="card-title">Unused Permissions</div>
        <div class="value">{unused}</div>
    </div>

    <div class="card">
        <div class="card-title">Policy Reduction</div>
        <div class="value">{reduction:.1f}%</div>
    </div>

    <div class="card">
        <div class="card-title">Average Risk Score</div>
        <div class="value">{avg_score:.1f}</div>
    </div>

    <div class="card">
        <div class="card-title">High Risk</div>
        <div class="value">{high}</div>
    </div>

    <div class="card">
        <div class="card-title">Medium Risk</div>
        <div class="value">{medium}</div>
    </div>

    <div class="card">
        <div class="card-title">Low Risk</div>
        <div class="value">{low}</div>
    </div>

</div>

<h2>Permissions</h2>

<table>

<tr>

<th>Action</th>

<th>Resource</th>

<th>Effect</th>

<th>Used</th>

<th>Events</th>

<th>Last Used</th>

<th>Severity</th>

<th>Score</th>

<th>Recommendation</th>

<th>Policies</th>

</tr>

{''.join(rows)}

</table>

</body>

</html>
"""

        output.write_text(
            html,
            encoding="utf-8",
        )

        print()
        print("=" * 70)
        print("HTML report generated")
        print(output)
        print("=" * 70)
