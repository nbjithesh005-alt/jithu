from datetime import datetime, timezone
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()


def utcnow():
    return datetime.now(timezone.utc)


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(180), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="student")  # student | admin
    current_stage = db.Column(db.String(80), default="10th / SSLC")
    district = db.Column(db.String(100), default="Bengaluru Urban")
    created_at = db.Column(db.DateTime, default=utcnow)

    bookmarks = db.relationship("Bookmark", backref="user", lazy=True, cascade="all, delete-orphan")

    def set_password(self, password: str) -> None:
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)


class Course(db.Model):
    __tablename__ = "courses"

    id = db.Column(db.Integer, primary_key=True)
    slug = db.Column(db.String(120), unique=True, nullable=False, index=True)
    title = db.Column(db.String(200), nullable=False)
    level = db.Column(db.String(60), nullable=False)       # After 10th | After 12th | After Graduation
    stream = db.Column(db.String(80), nullable=False)      # Science | Commerce | Arts | Multi-Stream | Diploma | ITI | Postgraduate
    category = db.Column(db.String(100), nullable=False)
    duration = db.Column(db.String(80), nullable=False)
    difficulty = db.Column(db.String(40), default="Moderate")
    description = db.Column(db.Text, nullable=False)
    eligibility = db.Column(db.Text, nullable=False)
    admission_procedure = db.Column(db.Text, nullable=False)
    entrance_exams = db.Column(db.String(255), nullable=False)
    subjects_overview = db.Column(db.Text, nullable=False)
    approx_fees = db.Column(db.String(180), nullable=False)
    college_options = db.Column(db.Text, nullable=False)
    career_opportunities = db.Column(db.Text, nullable=False)
    salary_range = db.Column(db.String(160), nullable=False)
    higher_education = db.Column(db.Text, nullable=False)
    pros_cons = db.Column(db.Text, nullable=False)         # Formatted as "Pros: ... || Cons: ..."
    image_path = db.Column(db.String(255), nullable=False)
    official_source = db.Column(db.String(255), nullable=False)
    source_url = db.Column(db.String(255), nullable=False)
    last_verified = db.Column(db.String(60), nullable=False, default="December 2026")
    is_featured = db.Column(db.Boolean, default=False)


class Career(db.Model):
    __tablename__ = "careers"

    id = db.Column(db.Integer, primary_key=True)
    slug = db.Column(db.String(120), unique=True, nullable=False, index=True)
    title = db.Column(db.String(200), nullable=False)
    category = db.Column(db.String(100), nullable=False)
    summary = db.Column(db.Text, nullable=False)
    what_it_involves = db.Column(db.Text, nullable=False)
    required_qualifications = db.Column(db.Text, nullable=False)
    relevant_courses = db.Column(db.String(255), nullable=False)
    necessary_skills = db.Column(db.Text, nullable=False)
    entrance_exams = db.Column(db.String(255), nullable=False)
    employment_opportunities = db.Column(db.Text, nullable=False)
    salary_range = db.Column(db.String(160), nullable=False)
    future_growth = db.Column(db.Text, nullable=False)
    how_to_enter = db.Column(db.Text, nullable=False)
    image_path = db.Column(db.String(255), nullable=False)
    official_source = db.Column(db.String(255), nullable=False)
    last_verified = db.Column(db.String(60), nullable=False, default="December 2026")


class EntranceExam(db.Model):
    __tablename__ = "entrance_exams"

    id = db.Column(db.Integer, primary_key=True)
    slug = db.Column(db.String(120), unique=True, nullable=False, index=True)
    name = db.Column(db.String(160), nullable=False)
    short_name = db.Column(db.String(60), nullable=False)
    level = db.Column(db.String(80), nullable=False)
    conducting_body = db.Column(db.String(180), nullable=False)
    purpose = db.Column(db.Text, nullable=False)
    eligibility = db.Column(db.Text, nullable=False)
    subjects = db.Column(db.String(255), nullable=False)
    exam_structure = db.Column(db.Text, nullable=False)
    application_process = db.Column(db.Text, nullable=False)
    preparation_guidance = db.Column(db.Text, nullable=False)
    official_website = db.Column(db.String(255), nullable=False)
    last_verified = db.Column(db.String(60), nullable=False, default="December 2026")


class College(db.Model):
    __tablename__ = "colleges"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(220), nullable=False)
    state = db.Column(db.String(100), nullable=False)
    district = db.Column(db.String(100), nullable=False)
    institution_type = db.Column(db.String(80), nullable=False)
    courses_offered = db.Column(db.Text, nullable=False)
    eligibility = db.Column(db.Text, nullable=False)
    admission_procedure = db.Column(db.Text, nullable=False)
    approx_fees = db.Column(db.String(160), nullable=False)
    budget_band = db.Column(db.String(40), nullable=False)  # Low | Moderate | High
    accreditation = db.Column(db.String(180), nullable=False)
    facilities = db.Column(db.Text, nullable=False)
    official_website = db.Column(db.String(255), nullable=False)
    last_verified = db.Column(db.String(60), nullable=False, default="December 2026")


class Scholarship(db.Model):
    __tablename__ = "scholarships"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(220), nullable=False)
    provider = db.Column(db.String(180), nullable=False)
    category = db.Column(db.String(80), nullable=False)
    eligibility = db.Column(db.Text, nullable=False)
    benefit_summary = db.Column(db.Text, nullable=False)
    required_documents = db.Column(db.Text, nullable=False)
    application_process = db.Column(db.Text, nullable=False)
    typical_window = db.Column(db.String(120), nullable=False)
    official_website = db.Column(db.String(255), nullable=False)
    last_verified = db.Column(db.String(60), nullable=False, default="December 2026")


class Bookmark(db.Model):
    __tablename__ = "bookmarks"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    item_type = db.Column(db.String(40), nullable=False)  # course | career
    item_id = db.Column(db.Integer, nullable=False)
    created_at = db.Column(db.DateTime, default=utcnow)


class MentorEnquiry(db.Model):
    __tablename__ = "mentor_enquiries"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    student_name = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(180), nullable=False)
    education_stage = db.Column(db.String(100), nullable=False)
    topic = db.Column(db.String(120), nullable=False)
    question = db.Column(db.Text, nullable=False)
    mentor_reply = db.Column(db.Text, default="")
    status = db.Column(db.String(40), default="Pending")  # Pending | Answered
    created_at = db.Column(db.DateTime, default=utcnow)


class SiteContent(db.Model):
    __tablename__ = "site_contents"

    id = db.Column(db.Integer, primary_key=True)
    content_key = db.Column(db.String(100), unique=True, nullable=False)
    title = db.Column(db.String(200), nullable=False)
    body = db.Column(db.Text, nullable=False)
    updated_at = db.Column(db.DateTime, default=utcnow, onupdate=utcnow)
