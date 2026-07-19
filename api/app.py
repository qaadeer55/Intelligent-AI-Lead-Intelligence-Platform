from flask import Flask, request, jsonify, render_template, session
from database import get_connection
import requests
from datetime import datetime
import uuid

app = Flask(
    __name__,
    template_folder="../frontend/templates",
    static_folder="../frontend/static"
)

app.secret_key = "ai_automation_project"

N8N_WEBHOOK_URL = "http://localhost:5678/webhook-test/lead-intelligence"

# ==========================================================
# HOME
# ==========================================================

@app.route("/")
def home():
    return render_template("index.html")


# ==========================================================
# PROCESSING PAGE
# ==========================================================

@app.route("/submit", methods=["POST"])
def submit():

    form = request.form

    lead_id = "LEAD-" + str(uuid.uuid4())[:8].upper()

    submitted_at = datetime.now().strftime("%d %B %Y, %I:%M:%S %p")

    data = {

        "lead_id": lead_id,

        "company_name": form["company_name"],
        "contact_person": form["contact_person"],
        "email": form["email"],
        "phone": form["phone"],
        "industry": form["industry"],
        "country": form["country"],
        "company_size": int(form["company_size"]),
        "requested_service": form["requested_service"],
        "project_description": form["project_description"],
        "estimated_budget": int(form["estimated_budget"]),
        "preferred_cloud": form["preferred_cloud"],
        "lead_source": form["lead_source"]

    }

    try:

        response = requests.post(
            N8N_WEBHOOK_URL,
            json=data,
            timeout=300
        )

        response.raise_for_status()

        session["lead_id"] = lead_id
        session["submitted_at"] = submitted_at

        return render_template(
            "processing.html",
            success_url="/success"
        )

    except requests.exceptions.RequestException as e:

        return f"""
        <h2>Submission Failed</h2>
        <p>{e}</p>
        <a href="/">Go Back</a>
        """, 500


# ==========================================================
# SUCCESS PAGE
# ==========================================================

@app.route("/success")
def success():

    return render_template(
        "success.html",
        lead_id=session.get("lead_id"),
        submitted_at=session.get("submitted_at")
    )


# ==========================================================
# INSERT LEAD
# ==========================================================

@app.route("/insertLead", methods=["POST"])
def insert_lead():

    data = request.json

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT lead_id FROM leads WHERE lead_id=?",
        (data["lead_id"],)
    )

    if cursor.fetchone():

        conn.close()

        return jsonify({
            "success": False,
            "message": "Lead already exists."
        })

    cursor.execute("""

        INSERT INTO leads(

            lead_id,
            company_name,
            contact_person,
            email,
            phone,
            industry,
            country,
            company_size,
            requested_service,
            project_description,
            estimated_budget,
            preferred_cloud,
            lead_source,
            priority,
            business_category,
            lead_priority,
            priority_score,
            workflow_status,
            processed_at,
            ai_summary,
            lead_quality,
            ai_recommendation,
            ai_status,
            ai_processed_at

        )

        VALUES(

        ?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?

        )

    """,

    (

        data["lead_id"],
        data["company_name"],
        data["contact_person"],
        data["email"],
        data["phone"],
        data["industry"],
        data["country"],
        data["company_size"],
        data["requested_service"],
        data["project_description"],
        data["estimated_budget"],
        data["preferred_cloud"],
        data["lead_source"],
        data["priority"],
        data["business_category"],
        data["lead_priority"],
        data["priority_score"],
        data["workflow_status"],
        data["processed_at"],
        data["ai_summary"],
        data["lead_quality"],
        data["ai_recommendation"],
        data["ai_status"],
        data["ai_processed_at"]

    ))

    conn.commit()
    conn.close()

    return jsonify({
        "success": True,
        "message": "Lead stored successfully."
    })


# ==========================================================
# GET ALL LEADS
# ==========================================================

@app.route("/getLeads", methods=["GET"])
def get_leads():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM leads
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return jsonify([dict(row) for row in rows])


# ==========================================================
# DASHBOARD PAGE
# ==========================================================

@app.route("/dashboard")
def dashboard():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM leads")
    total_leads = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM leads WHERE lead_priority='High'")
    high_priority = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM leads WHERE lead_priority='Medium'")
    medium_priority = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM leads WHERE lead_priority='Low'")
    low_priority = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM leads
        WHERE ai_status='Completed'
    """)
    ai_processed = cursor.fetchone()[0]

    cursor.execute("""
        SELECT AVG(priority_score)
        FROM leads
    """)

    avg_priority = cursor.fetchone()[0]

    if avg_priority is None:
        avg_priority = 0

    dashboard = {

        "total_leads": total_leads,
        "high_priority": high_priority,
        "medium_priority": medium_priority,
        "low_priority": low_priority,
        "ai_processed": ai_processed,
        "average_priority": round(avg_priority, 2)

    }

    conn.close()

    return render_template(
        "dashboard.html",
        dashboard=dashboard
    )


# ==========================================================
# DASHBOARD DATA API
# ==========================================================

@app.route("/dashboardData")
def dashboard_data():

    conn = get_connection()
    cursor = conn.cursor()

    # ----------------------------------------------------
    # Latest Leads
    # ----------------------------------------------------

    cursor.execute("""
        SELECT *
        FROM leads
        ORDER BY id DESC
        LIMIT 10
    """)

    latest = [dict(row) for row in cursor.fetchall()]

    # ----------------------------------------------------
    # Category Distribution
    # ----------------------------------------------------

    cursor.execute("""
        SELECT
            business_category,
            COUNT(*) AS total
        FROM leads
        GROUP BY business_category
    """)

    categories = [dict(row) for row in cursor.fetchall()]

    # ----------------------------------------------------
    # Priority Distribution
    # ----------------------------------------------------

    cursor.execute("""
        SELECT
            lead_priority,
            COUNT(*) AS total
        FROM leads
        GROUP BY lead_priority
    """)

    priorities = [dict(row) for row in cursor.fetchall()]

    # ----------------------------------------------------
    # Country Distribution
    # ----------------------------------------------------

    cursor.execute("""
        SELECT
            country,
            COUNT(*) AS total
        FROM leads
        GROUP BY country
    """)

    countries = [dict(row) for row in cursor.fetchall()]

    # ====================================================
    # REPORTING MODULE
    # ====================================================

    # ----------------------------------------------------
    # Lead Summary
    # ----------------------------------------------------

    cursor.execute("""
        SELECT COUNT(*)
        FROM leads
    """)

    total_leads = cursor.fetchone()[0]

    cursor.execute("""
        SELECT AVG(estimated_budget)
        FROM leads
    """)

    avg_budget = cursor.fetchone()[0]

    if avg_budget is None:
        avg_budget = 0

    # ----------------------------------------------------
    # Category Analytics Report
    # ----------------------------------------------------

    cursor.execute("""
        SELECT
            business_category,
            COUNT(*) AS total
        FROM leads
        GROUP BY business_category
        ORDER BY total DESC
    """)

    category_report = [dict(row) for row in cursor.fetchall()]

    # ----------------------------------------------------
    # Priority Analytics Report
    # ----------------------------------------------------

    cursor.execute("""
        SELECT
            lead_priority,
            COUNT(*) AS total
        FROM leads
        GROUP BY lead_priority
        ORDER BY total DESC
    """)

    priority_report = [dict(row) for row in cursor.fetchall()]

    # ----------------------------------------------------
    # Workflow Metrics
    # ----------------------------------------------------

    cursor.execute("""
        SELECT
            workflow_status,
            COUNT(*) AS total
        FROM leads
        GROUP BY workflow_status
        ORDER BY total DESC
    """)

    workflow_metrics = [dict(row) for row in cursor.fetchall()]

    # ----------------------------------------------------
    # Activity History
    # ----------------------------------------------------

    cursor.execute("""
        SELECT
            lead_id,
            company_name,
            processed_at
        FROM leads
        ORDER BY processed_at DESC
        LIMIT 10
    """)

    activity_history = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return jsonify({

        # Existing Dashboard Data

        "latest_leads": latest,

        "categories": categories,

        "priorities": priorities,

        "countries": countries,

        # Reporting Module

        "lead_summary": {

            "total_leads": total_leads,

            "average_budget": round(avg_budget, 2)

        },

        "category_report": category_report,

        "priority_report": priority_report,

        "workflow_metrics": workflow_metrics,

        "activity_history": activity_history

    })

# ==========================================================
# RUN APPLICATION
# ==========================================================

if __name__ == "__main__":
    app.run(port=5000, debug=True)