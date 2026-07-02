import os
import uuid
import traceback
from flask import (
    Blueprint,
    render_template,
    redirect,
    url_for,
    flash,
    request,
    current_app,
)
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from extensions import db
from models import ResumeAnalysis
from services.resume_parser import extract_text_from_pdf, ResumeParserError
from services.openai_service import analyze_resume_with_openai

main_bp = Blueprint("main", __name__, template_folder="../templates")


def allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in current_app.config["ALLOWED_EXTENSIONS"]


@main_bp.route("/")
def index():
    return render_template("index.html")


@main_bp.route("/dashboard")
@login_required
def dashboard():
    recent_analyses = (
        ResumeAnalysis.query.filter_by(user_id=current_user.id)
        .order_by(ResumeAnalysis.created_at.desc())
        .limit(5)
        .all()
    )
    return render_template("dashboard.html", recent_analyses=recent_analyses)


@main_bp.route("/analyze", methods=["POST"])
@login_required
def analyze():
    resume_file = request.files.get("resume_file")
    job_description = request.form.get("job_description", "").strip()
    job_title = request.form.get("job_title", "").strip() or "Untitled Role"

    if not resume_file or resume_file.filename == "":
        flash("Please upload a resume PDF file.", "danger")
        return redirect(url_for("main.dashboard"))

    if not allowed_file(resume_file.filename):
        flash("Only PDF resumes are allowed.", "danger")
        return redirect(url_for("main.dashboard"))

    if not job_description or len(job_description) < 100:
        flash("Job description must be at least 100 characters.", "danger")
        return redirect(url_for("main.dashboard"))

    filename = secure_filename(resume_file.filename)
    unique_name = f"{uuid.uuid4().hex}_{filename}"
    upload_path = os.path.join(current_app.config["UPLOAD_FOLDER"], unique_name)
    os.makedirs(current_app.config["UPLOAD_FOLDER"], exist_ok=True)
    resume_file.save(upload_path)

    try:
        resume_text = extract_text_from_pdf(upload_path)
        analysis = analyze_resume_with_openai(resume_text, job_description)
    except ResumeParserError as exc:
        flash(str(exc), "danger")
        return redirect(url_for("main.dashboard"))
    except Exception as exc:
        traceback.print_exc()
        print(exc)
        flash(str(exc), "danger")
        return redirect(url_for("main.dashboard"))

    result = ResumeAnalysis(
        user_id=current_user.id,
        resume_filename=unique_name,
        job_title=job_title,
        ats_score=analysis["ats_score"],
        analysis_json=analysis,
    )
    db.session.add(result)
    db.session.commit()

    return render_template("result.html", analysis=analysis, resume_filename=unique_name, job_title=job_title)


@main_bp.route("/history")
@login_required
def history():
    analyses = (
        ResumeAnalysis.query.filter_by(user_id=current_user.id)
        .order_by(ResumeAnalysis.created_at.desc())
        .all()
    )
    return render_template("history.html", analyses=analyses)


@main_bp.route("/history/<int:analysis_id>")
@login_required
def view_analysis(analysis_id):
    analysis_record = ResumeAnalysis.query.filter_by(id=analysis_id, user_id=current_user.id).first()
    if not analysis_record:
        flash("Analysis not found.", "warning")
        return redirect(url_for("main.history"))

    return render_template(
        "result.html",
        analysis=analysis_record.analysis_json,
        resume_filename=analysis_record.resume_filename,
        job_title=analysis_record.job_title,
        viewed_at=analysis_record.created_at,
    )
