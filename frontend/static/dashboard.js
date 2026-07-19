let categoryChart;
let priorityChart;
let countryChart;

async function loadDashboard() {

    const response = await fetch("/dashboardData");
    const data = await response.json();

    // ======================================================
    // Latest Leads Table
    // ======================================================

    const tableBody = document.getElementById("leadTableBody");
    tableBody.innerHTML = "";

    data.latest_leads.forEach((lead) => {

        tableBody.innerHTML += `

        <tr>

            <td>${lead.lead_id}</td>

            <td>${lead.company_name}</td>

            <td>${lead.requested_service}</td>

            <td>${lead.lead_priority}</td>

            <td>${lead.lead_quality ?? "-"}</td>

            <td>${lead.ai_status ?? "-"}</td>

        </tr>

        `;

    });

    // ======================================================
    // Category Chart
    // ======================================================

    if (categoryChart) {
        categoryChart.destroy();
    }

    categoryChart = new Chart(

        document.getElementById("categoryChart"),

        {

            type: "pie",

            data: {

                labels: data.categories.map(item => item.business_category),

                datasets: [

                    {

                        data: data.categories.map(item => item.total)

                    }

                ]

            }

        }

    );

    // ======================================================
    // Priority Chart
    // ======================================================

    if (priorityChart) {
        priorityChart.destroy();
    }

    priorityChart = new Chart(

        document.getElementById("priorityChart"),

        {

            type: "bar",

            data: {

                labels: data.priorities.map(item => item.lead_priority),

                datasets: [

                    {

                        label: "Leads",

                        data: data.priorities.map(item => item.total)

                    }

                ]

            }

        }

    );

    // ======================================================
    // Country Chart
    // ======================================================

    if (countryChart) {
        countryChart.destroy();
    }

    countryChart = new Chart(

        document.getElementById("countryChart"),

        {

            type: "doughnut",

            data: {

                labels: data.countries.map(item => item.country),

                datasets: [

                    {

                        data: data.countries.map(item => item.total)

                    }

                ]

            }

        }

    );

    // ======================================================
    // Lead Summary Report
    // ======================================================

    document.getElementById("leadSummary").innerHTML = `

        <p><strong>Total Leads:</strong> ${data.lead_summary.total_leads}</p>

        <p><strong>Average Budget:</strong> $${data.lead_summary.average_budget}</p>

    `;

    // ======================================================
    // Category Analytics
    // ======================================================

    let categoryHTML = "";

    data.category_report.forEach((item) => {

        categoryHTML += `

            <p>

                <strong>${item.business_category}</strong>

                : ${item.total} Leads

            </p>

        `;

    });

    document.getElementById("categoryAnalytics").innerHTML = categoryHTML;

    // ======================================================
    // Priority Analytics
    // ======================================================

    let priorityHTML = "";

    data.priority_report.forEach((item) => {

        priorityHTML += `

            <p>

                <strong>${item.lead_priority}</strong>

                : ${item.total} Leads

            </p>

        `;

    });

    document.getElementById("priorityAnalytics").innerHTML = priorityHTML;

    // ======================================================
    // Workflow Metrics
    // ======================================================

    let workflowHTML = "";

    data.workflow_metrics.forEach((item) => {

        workflowHTML += `

            <p>

                <strong>${item.workflow_status}</strong>

                : ${item.total}

            </p>

        `;

    });

    document.getElementById("workflowMetrics").innerHTML = workflowHTML;

    // ======================================================
    // Activity History
    // ======================================================

    let activityHTML = "";

    data.activity_history.forEach((item) => {

        activityHTML += `

            <p>

                <strong>${item.lead_id}</strong><br>

                ${item.company_name}<br>

                <small>${item.processed_at}</small>

            </p>

            <hr>

        `;

    });

    document.getElementById("activityHistory").innerHTML = activityHTML;

}

// ======================================================
// Search
// ======================================================

document.getElementById("searchBox").addEventListener("keyup", function () {

    const keyword = this.value.toLowerCase();

    const rows = document.querySelectorAll("#leadTableBody tr");

    rows.forEach((row) => {

        const company = row.cells[1].innerText.toLowerCase();

        row.style.display = company.includes(keyword) ? "" : "none";

    });

});

// ======================================================
// Priority Filter
// ======================================================

document.getElementById("priorityFilter").addEventListener("change", function () {

    const selected = this.value;

    const rows = document.querySelectorAll("#leadTableBody tr");

    rows.forEach((row) => {

        const priority = row.cells[3].innerText;

        if (selected === "" || priority === selected) {

            row.style.display = "";

        } else {

            row.style.display = "none";

        }

    });

});

// ======================================================
// Refresh Dashboard
// ======================================================

document.getElementById("refreshBtn").addEventListener("click", () => {

    loadDashboard();

});

// ======================================================
// Initial Load
// ======================================================

loadDashboard();