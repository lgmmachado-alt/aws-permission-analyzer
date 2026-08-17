'use strict';

// =====================================================
// AWS Permission Analyzer
// Frontend v3.1
// =====================================================

document.addEventListener("DOMContentLoaded", () => {

    initializeSearch();
    initializeSorting();
    initializeFilters();

});

// =====================================================
// SEARCH
// =====================================================

function initializeSearch() {

    const input = document.getElementById("permissionSearch");

    if (!input)
        return;

    input.addEventListener("input", applyFilters);

}

// =====================================================
// FILTER
// =====================================================

function initializeFilters() {

    const select = document.getElementById("statusFilter");

    if (!select)
        return;

    select.addEventListener("change", applyFilters);

}

function applyFilters() {

    const search =
        (
            document.getElementById("permissionSearch")?.value || ""
        ).toLowerCase();

    const status =
        document.getElementById("statusFilter")?.value || "all";

    document
        .querySelectorAll("#permissionTable tbody tr")
        .forEach(row => {

            const matchesSearch =
                row.innerText
                    .toLowerCase()
                    .includes(search);

            const isUsed =
                row.dataset.used === "true";

            let matchesStatus = true;

            if (status === "used")
                matchesStatus = isUsed;

            else if (status === "unused")
                matchesStatus = !isUsed;

            row.style.display =
                matchesSearch && matchesStatus
                    ? ""
                    : "none";

        });

}

// =====================================================
// SORT
// =====================================================

function initializeSorting() {

    document
        .querySelectorAll("#permissionTable thead th")
        .forEach((header, index) => {

            header.style.cursor = "pointer";

            header.addEventListener("click", () => {

                sortTable(index);

            });

        });

}

function sortTable(column) {

    const table = document.getElementById("permissionTable");

    if (!table)
        return;

    const tbody = table.tBodies[0];

    const rows = Array.from(tbody.rows);

    const ascending =
        table.dataset.sort !== "asc";

    rows.sort((a, b) => {

        const valueA =
            a.cells[column].innerText.trim();

        const valueB =
            b.cells[column].innerText.trim();

        const numberA = Number(valueA);
        const numberB = Number(valueB);

        if (
            !isNaN(numberA) &&
            !isNaN(numberB)
        ) {

            return ascending
                ? numberA - numberB
                : numberB - numberA;

        }

        return ascending
            ? valueA.localeCompare(valueB)
            : valueB.localeCompare(valueA);

    });

    rows.forEach(row => tbody.appendChild(row));

    table.dataset.sort =
        ascending
            ? "asc"
            : "desc";

}

// =====================================================
// UTIL
// =====================================================

function showToast(message) {

    console.log(message);

}
