-- Reference Relational Schema for Youth Mentoring Programs (PostgreSQL / MySQL Compatible)
-- Default runtime uses SQLAlchemy ORM (SQLite locally or PostgreSQL/MySQL via DATABASE_URL).

CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name VARCHAR(150) NOT NULL,
    email VARCHAR(180) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'student', -- 'student' | 'admin'
    current_stage VARCHAR(80) DEFAULT '10th / SSLC',
    district VARCHAR(100) DEFAULT 'Bengaluru Urban',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS courses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    slug VARCHAR(120) UNIQUE NOT NULL,
    title VARCHAR(200) NOT NULL,
    level VARCHAR(60) NOT NULL,        -- 'After 10th' | 'After 12th' | 'After Graduation'
    stream VARCHAR(80) NOT NULL,       -- 'Science' | 'Commerce' | 'Arts' | 'Multi-Stream' | 'Diploma' | 'ITI' | 'Postgraduate'
    category VARCHAR(100) NOT NULL,
    duration VARCHAR(80) NOT NULL,
    difficulty VARCHAR(40) DEFAULT 'Moderate',
    description TEXT NOT NULL,
    eligibility TEXT NOT NULL,
    admission_procedure TEXT NOT NULL,
    entrance_exams VARCHAR(255) NOT NULL,
    subjects_overview TEXT NOT NULL,
    approx_fees VARCHAR(180) NOT NULL,
    college_options TEXT NOT NULL,
    career_opportunities TEXT NOT NULL,
    salary_range VARCHAR(160) NOT NULL,
    higher_education TEXT NOT NULL,
    pros_cons TEXT NOT NULL,
    image_path VARCHAR(255) NOT NULL,
    official_source VARCHAR(255) NOT NULL,
    source_url VARCHAR(255) NOT NULL,
    last_verified VARCHAR(60) NOT NULL,
    is_featured BOOLEAN DEFAULT 0
);

CREATE TABLE IF NOT EXISTS careers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    slug VARCHAR(120) UNIQUE NOT NULL,
    title VARCHAR(200) NOT NULL,
    category VARCHAR(100) NOT NULL,
    summary TEXT NOT NULL,
    what_it_involves TEXT NOT NULL,
    required_qualifications TEXT NOT NULL,
    relevant_courses VARCHAR(255) NOT NULL,
    necessary_skills TEXT NOT NULL,
    entrance_exams VARCHAR(255) NOT NULL,
    employment_opportunities TEXT NOT NULL,
    salary_range VARCHAR(160) NOT NULL,
    future_growth TEXT NOT NULL,
    how_to_enter TEXT NOT NULL,
    image_path VARCHAR(255) NOT NULL,
    official_source VARCHAR(255) NOT NULL,
    last_verified VARCHAR(60) NOT NULL
);

CREATE TABLE IF NOT EXISTS entrance_exams (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    slug VARCHAR(120) UNIQUE NOT NULL,
    name VARCHAR(160) NOT NULL,
    short_name VARCHAR(60) NOT NULL,
    level VARCHAR(80) NOT NULL,
    conducting_body VARCHAR(180) NOT NULL,
    purpose TEXT NOT NULL,
    eligibility TEXT NOT NULL,
    subjects VARCHAR(255) NOT NULL,
    exam_structure TEXT NOT NULL,
    application_process TEXT NOT NULL,
    preparation_guidance TEXT NOT NULL,
    official_website VARCHAR(255) NOT NULL,
    last_verified VARCHAR(60) NOT NULL
);

CREATE TABLE IF NOT EXISTS colleges (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(220) NOT NULL,
    state VARCHAR(100) NOT NULL,
    district VARCHAR(100) NOT NULL,
    institution_type VARCHAR(80) NOT NULL, -- 'Government' | 'Private' | 'University' | 'Polytechnic' | 'ITI' | 'Medical' | 'Engineering' | 'Commerce & Arts'
    courses_offered TEXT NOT NULL,
    eligibility TEXT NOT NULL,
    admission_procedure TEXT NOT NULL,
    approx_fees VARCHAR(160) NOT NULL,
    budget_band VARCHAR(40) NOT NULL,      -- 'Low' | 'Moderate' | 'High'
    accreditation VARCHAR(180) NOT NULL,
    facilities TEXT NOT NULL,
    official_website VARCHAR(255) NOT NULL,
    last_verified VARCHAR(60) NOT NULL
);

CREATE TABLE IF NOT EXISTS scholarships (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(220) NOT NULL,
    provider VARCHAR(180) NOT NULL,
    category VARCHAR(80) NOT NULL,         -- 'State' | 'National' | 'Merit' | 'Need-Based' | 'Category-Specific' | 'Education Loan' | 'Fee Concession'
    eligibility TEXT NOT NULL,
    benefit_summary TEXT NOT NULL,
    required_documents TEXT NOT NULL,
    application_process TEXT NOT NULL,
    typical_window VARCHAR(120) NOT NULL,
    official_website VARCHAR(255) NOT NULL,
    last_verified VARCHAR(60) NOT NULL
);

CREATE TABLE IF NOT EXISTS bookmarks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    item_type VARCHAR(40) NOT NULL,        -- 'course' | 'career'
    item_id INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS mentor_enquiries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NULL,
    student_name VARCHAR(150) NOT NULL,
    email VARCHAR(180) NOT NULL,
    education_stage VARCHAR(100) NOT NULL,
    topic VARCHAR(120) NOT NULL,
    question TEXT NOT NULL,
    mentor_reply TEXT DEFAULT '',
    status VARCHAR(40) DEFAULT 'Pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS site_contents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content_key VARCHAR(100) UNIQUE NOT NULL,
    title VARCHAR(200) NOT NULL,
    body TEXT NOT NULL,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
