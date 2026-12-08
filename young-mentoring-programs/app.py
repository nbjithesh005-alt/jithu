import os
import re
from functools import wraps
from flask import (
    Flask, render_template, request, redirect, url_for,
    flash, session, jsonify, abort
)
from sqlalchemy import or_
from config import Config
from models import (
    db, User, Course, Career, EntranceExam, College,
    Scholarship, Bookmark, MentorEnquiry, SiteContent
)
from seed_data import seed_database
from seed_data_catalog import (
    PUC_STREAMS, DIPLOMA_BRANCHES, ITI_TRADES,
    OTHER_AFTER_10TH, DIPLOMA_ITI_PROGRESSIONS,
    AFTER_GRAD_PATHS, ROADMAPS, FAQS
)


def slugify(text: str) -> str:
    val = re.sub(r"[^a-zA-Z0-9]+", "-", text.strip().lower()).strip("-")
    return val or "item"


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    os.makedirs(os.path.join(app.root_path, "instance"), exist_ok=True)
    db.init_app(app)

    with app.app_context():
        db.create_all()
        seed_database()

    # ---------- Helpers & Decorators ----------
    def current_user():
        uid = session.get("user_id")
        if not uid:
            return None
        return db.session.get(User, uid)

    def login_required(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            if not current_user():
                flash("Please sign in to access this page.", "warning")
                return redirect(url_for("login", next=request.path))
            return fn(*args, **kwargs)
        return wrapper

    def admin_required(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            user = current_user()
            if not user or user.role != "admin":
                flash("Administrator access is required for that section.", "error")
                return redirect(url_for("login", next=request.path))
            return fn(*args, **kwargs)
        return wrapper

    @app.context_processor
    def inject_globals():
        user = current_user()
        bookmarked_courses = set()
        bookmarked_careers = set()
        if user:
            for b in Bookmark.query.filter_by(user_id=user.id).all():
                if b.item_type == "course":
                    bookmarked_courses.add(b.item_id)
                elif b.item_type == "career":
                    bookmarked_careers.add(b.item_id)
        notice = SiteContent.query.filter_by(content_key="homepage_announcement").first()
        return dict(
            user=user,
            bookmarked_courses=bookmarked_courses,
            bookmarked_careers=bookmarked_careers,
            site_notice=notice,
        )

    # ---------- Homepage ----------
    @app.route("/")
    def index():
        featured_courses = Course.query.filter_by(is_featured=True).limit(6).all()
        all_courses = Course.query.order_by(Course.id.asc()).limit(9).all()
        featured_careers = Career.query.order_by(Career.id.asc()).limit(8).all()
        popular_exams = EntranceExam.query.order_by(EntranceExam.id.asc()).limit(8).all()
        sample_colleges = College.query.order_by(College.id.asc()).limit(6).all()
        top_scholarships = Scholarship.query.order_by(Scholarship.id.asc()).limit(4).all()
        about_block = SiteContent.query.filter_by(content_key="about_mission").first()
        stats = {
            "courses": Course.query.count(),
            "careers": Career.query.count(),
            "exams": EntranceExam.query.count(),
            "colleges": College.query.count(),
            "scholarships": Scholarship.query.count(),
        }
        return render_template(
            "index.html",
            featured_courses=featured_courses,
            all_courses=all_courses,
            featured_careers=featured_careers,
            popular_exams=popular_exams,
            sample_colleges=sample_colleges,
            top_scholarships=top_scholarships,
            puc_streams=PUC_STREAMS,
            roadmaps=ROADMAPS[:3],
            faqs=FAQS,
            about_block=about_block,
            stats=stats,
        )

    # ---------- After 10th Education Hub ----------
    @app.route("/after-10th")
    def after_10th():
        return render_template(
            "after_10th.html",
            puc_streams=PUC_STREAMS,
            diploma_branches=DIPLOMA_BRANCHES,
            iti_trades=ITI_TRADES,
            other_options=OTHER_AFTER_10TH,
        )

    # ---------- PUC Stream Explorer ----------
    @app.route("/puc/<stream_slug>")
    def puc_stream(stream_slug):
        stream_data = PUC_STREAMS.get(stream_slug.lower())
        if not stream_data:
            abort(404)
        all_streams = PUC_STREAMS
        related_courses = Course.query.filter(
            or_(Course.stream.ilike(f"%{stream_data['short_name'].split()[0]}%"), Course.stream == "Multi-Stream")
        ).limit(6).all()
        return render_template(
            "puc_stream.html",
            stream=stream_data,
            all_streams=all_streams,
            related_courses=related_courses,
        )

    # ---------- After 2nd PUC / 12th ----------
    @app.route("/after-12th")
    def after_12th():
        stream_filter = request.args.get("stream", "All")
        query = Course.query.filter_by(level="After 12th")
        if stream_filter != "All":
            query = query.filter(Course.stream.ilike(f"%{stream_filter}%"))
        courses = query.order_by(Course.stream.asc(), Course.id.asc()).all()
        return render_template(
            "after_12th.html",
            courses=courses,
            active_stream=stream_filter,
        )

    # ---------- Course Detail (12-point breakdown) ----------
    @app.route("/course/<slug>")
    def course_detail(slug):
        course = Course.query.filter_by(slug=slug).first_or_404()
        pros, cons = "", ""
        if "||" in course.pros_cons:
            parts = course.pros_cons.split("||", 1)
            pros = parts[0].replace("Pros:", "").strip()
            cons = parts[1].replace("Cons:", "").strip()
        else:
            pros = course.pros_cons
        related = Course.query.filter(Course.id != course.id, Course.stream == course.stream).limit(3).all()
        all_courses_min = Course.query.with_entities(Course.slug, Course.title).order_by(Course.title.asc()).all()
        return render_template(
            "course_detail.html",
            course=course,
            pros=pros,
            cons=cons,
            related=related,
            all_courses_min=all_courses_min,
        )

    # ---------- After Diploma & ITI ----------
    @app.route("/after-diploma-iti")
    def diploma_iti():
        diploma_roadmaps = [r for r in ROADMAPS if r["id"] in ("diploma-eng", "iti-skill")]
        return render_template(
            "diploma_iti.html",
            progressions=DIPLOMA_ITI_PROGRESSIONS,
            diploma_branches=DIPLOMA_BRANCHES,
            iti_trades=ITI_TRADES,
            roadmaps=diploma_roadmaps,
        )

    # ---------- After Graduation & Postgraduation ----------
    @app.route("/after-graduation")
    def after_graduation():
        pg_courses = Course.query.filter_by(level="After Graduation").all()
        pg_exams = EntranceExam.query.filter(
            or_(
                EntranceExam.level.ilike("%Graduation%"),
                EntranceExam.short_name.in_(["GATE", "CAT", "UPSC / KAS"]),
            )
        ).all()
        return render_template(
            "after_grad.html",
            paths=AFTER_GRAD_PATHS,
            pg_courses=pg_courses,
            pg_exams=pg_exams,
        )

    # ---------- Career Explorer ----------
    @app.route("/careers")
    def careers():
        cat = request.args.get("category", "All")
        q = request.args.get("q", "").strip()
        query = Career.query
        if cat != "All":
            query = query.filter(Career.category.ilike(f"%{cat}%"))
        if q:
            query = query.filter(
                or_(
                    Career.title.ilike(f"%{q}%"),
                    Career.summary.ilike(f"%{q}%"),
                    Career.necessary_skills.ilike(f"%{q}%"),
                )
            )
        items = query.order_by(Career.category.asc(), Career.title.asc()).all()
        categories = [r[0] for r in db.session.query(Career.category).distinct().order_by(Career.category.asc()).all()]
        return render_template(
            "careers.html",
            careers=items,
            categories=categories,
            active_category=cat,
            q=q,
        )

    @app.route("/career/<slug>")
    def career_detail(slug):
        career = Career.query.filter_by(slug=slug).first_or_404()
        related = Career.query.filter(Career.id != career.id, Career.category == career.category).limit(3).all()
        return render_template("career_detail.html", career=career, related=related)

    # ---------- Entrance Exam Directory ----------
    @app.route("/exams")
    def exams():
        level = request.args.get("level", "All")
        q = request.args.get("q", "").strip()
        query = EntranceExam.query
        if level != "All":
            query = query.filter(EntranceExam.level.ilike(f"%{level}%"))
        if q:
            query = query.filter(
                or_(
                    EntranceExam.name.ilike(f"%{q}%"),
                    EntranceExam.short_name.ilike(f"%{q}%"),
                    EntranceExam.purpose.ilike(f"%{q}%"),
                )
            )
        exam_list = query.order_by(EntranceExam.id.asc()).all()
        return render_template("exams.html", exams=exam_list, active_level=level, q=q)

    # ---------- College Finder ----------
    @app.route("/colleges")
    def colleges():
        state = request.args.get("state", "All")
        district = request.args.get("district", "All")
        inst_type = request.args.get("type", "All")
        budget = request.args.get("budget", "All")
        course_q = request.args.get("course", "").strip()

        query = College.query
        if state != "All":
            query = query.filter(College.state == state)
        if district != "All":
            query = query.filter(College.district.ilike(f"%{district}%"))
        if inst_type != "All":
            query = query.filter(College.institution_type.ilike(f"%{inst_type}%"))
        if budget != "All":
            query = query.filter(College.budget_band == budget)
        if course_q:
            query = query.filter(
                or_(
                    College.courses_offered.ilike(f"%{course_q}%"),
                    College.name.ilike(f"%{course_q}%"),
                )
            )

        college_list = query.order_by(College.name.asc()).all()
        states = [r[0] for r in db.session.query(College.state).distinct().order_by(College.state.asc()).all()]
        districts = [r[0] for r in db.session.query(College.district).distinct().order_by(College.district.asc()).all()]
        types = [r[0] for r in db.session.query(College.institution_type).distinct().order_by(College.institution_type.asc()).all()]
        return render_template(
            "colleges.html",
            colleges=college_list,
            states=states,
            districts=districts,
            types=types,
            filters=dict(state=state, district=district, type=inst_type, budget=budget, course=course_q),
        )

    # ---------- Scholarships ----------
    @app.route("/scholarships")
    def scholarships():
        cat = request.args.get("category", "All")
        query = Scholarship.query
        if cat != "All":
            query = query.filter(Scholarship.category == cat)
        items = query.order_by(Scholarship.id.asc()).all()
        categories = [r[0] for r in db.session.query(Scholarship.category).distinct().order_by(Scholarship.category.asc()).all()]
        return render_template("scholarships.html", scholarships=items, categories=categories, active_category=cat)

    # ---------- Interactive Tools ----------
    @app.route("/career-finder", methods=["GET", "POST"])
    def career_finder():
        recommendations = None
        selected = {}
        if request.method == "POST":
            stage = request.form.get("stage", "after_10th")
            interest = request.form.get("interest", "tech")
            subject = request.form.get("subject", "maths")
            goal = request.form.get("goal", "degree")
            selected = dict(stage=stage, interest=interest, subject=subject, goal=goal)

            # Build tailored, transparent pathway guidance
            keyword_map = {
                "tech": ["Engineering", "Computer", "Software", "BCA", "Diploma"],
                "healthcare": ["Medical", "Nursing", "Pharmacy", "Biotech", "Doctor"],
                "finance": ["Commerce", "Chartered", "Economics", "B.Com", "MBA"],
                "law_policy": ["Law", "Civil", "Arts", "Journalism", "Social"],
                "creative": ["Design", "Architecture", "Media", "Hospitality"],
                "hands_on": ["Diploma", "ITI", "Skilled", "Agriculture", "Aviation"],
            }
            kws = keyword_map.get(interest, ["Engineering"])
            course_filters = [Course.title.ilike(f"%{k}%") | Course.category.ilike(f"%{k}%") for k in kws]
            career_filters = [Career.title.ilike(f"%{k}%") | Career.category.ilike(f"%{k}%") for k in kws]

            matched_courses = Course.query.filter(or_(*course_filters)).limit(4).all()
            matched_careers = Career.query.filter(or_(*career_filters)).limit(4).all()

            stream_advice = {
                "tech": "Recommended PUC / 10+2 Track: PCMC or PCME (or 3-Year Polytechnic Diploma in CSE/ECE after 10th).",
                "healthcare": "Recommended PUC / 10+2 Track: PCMB (Physics, Chemistry, Mathematics, Biology) for NEET UG & KCET Nursing/Allied/Agri.",
                "finance": "Recommended PUC / 10+2 Track: SEBA, BEBA, or CEBA in PUC Commerce.",
                "law_policy": "Recommended PUC / 10+2 Track: HEPS / HEPG (Arts) or HEBA (Commerce) — great overlap with CLAT & UPSC/KPSC.",
                "creative": "Recommended PUC / 10+2 Track: PCMC/PCM (mandatory for B.Arch/NATA) or Any PUC Stream for B.Des/Media/Hospitality.",
                "hands_on": "Recommended Track: 3-Year Polytechnic Diploma (DTE Karnataka) or 1–2 Year NCVT ITI Trade with NAPS Apprenticeship.",
            }.get(interest, "")

            recommendations = {
                "stream_advice": stream_advice,
                "courses": matched_courses,
                "careers": matched_careers,
            }
        return render_template("interactive/career_finder.html", recommendations=recommendations, selected=selected)

    @app.route("/compare")
    def compare_courses():
        all_courses = Course.query.order_by(Course.title.asc()).all()
        c1_slug = request.args.get("c1") or (all_courses[0].slug if len(all_courses) > 0 else "")
        c2_slug = request.args.get("c2") or (all_courses[1].slug if len(all_courses) > 1 else "")
        c3_slug = request.args.get("c3", "")

        selected_courses = []
        for s in (c1_slug, c2_slug, c3_slug):
            if s:
                obj = Course.query.filter_by(slug=s).first()
                if obj and obj not in selected_courses:
                    selected_courses.append(obj)
        return render_template(
            "interactive/compare.html",
            all_courses=all_courses,
            selected_courses=selected_courses,
            c1=c1_slug,
            c2=c2_slug,
            c3=c3_slug,
        )

    @app.route("/roadmaps")
    def roadmaps():
        return render_template("interactive/roadmaps.html", roadmaps=ROADMAPS)

    @app.route("/ask-mentor", methods=["GET", "POST"])
    def ask_mentor():
        if request.method == "POST":
            user = current_user()
            student_name = request.form.get("student_name", "").strip()
            email = request.form.get("email", "").strip()
            stage = request.form.get("education_stage", "10th / SSLC").strip()
            topic = request.form.get("topic", "Course Selection").strip()
            question = request.form.get("question", "").strip()

            if not student_name or not email or not question:
                flash("Please fill in your name, email, and question.", "error")
            else:
                enq = MentorEnquiry(
                    user_id=user.id if user else None,
                    student_name=student_name,
                    email=email,
                    education_stage=stage,
                    topic=topic,
                    question=question,
                    status="Pending",
                )
                db.session.add(enq)
                db.session.commit()
                flash("Your question has been submitted to our mentors! You can track replies on your Student Dashboard.", "success")
                return redirect(url_for("ask_mentor"))

        answered_qas = MentorEnquiry.query.filter_by(status="Answered").order_by(MentorEnquiry.id.desc()).all()
        return render_template("interactive/ask_mentor.html", answered_qas=answered_qas)

    # ---------- Website-Wide Search & Live Autocomplete API ----------
    def perform_search(q: str):
        like = f"%{q}%"
        courses = Course.query.filter(
            or_(Course.title.ilike(like), Course.description.ilike(like), Course.subjects_overview.ilike(like), Course.stream.ilike(like))
        ).all()
        careers = Career.query.filter(
            or_(Career.title.ilike(like), Career.summary.ilike(like), Career.category.ilike(like), Career.necessary_skills.ilike(like))
        ).all()
        exams = EntranceExam.query.filter(
            or_(EntranceExam.name.ilike(like), EntranceExam.short_name.ilike(like), EntranceExam.purpose.ilike(like))
        ).all()
        colleges = College.query.filter(
            or_(College.name.ilike(like), College.courses_offered.ilike(like), College.district.ilike(like))
        ).all()
        scholarships = Scholarship.query.filter(
            or_(Scholarship.title.ilike(like), Scholarship.eligibility.ilike(like), Scholarship.provider.ilike(like))
        ).all()
        puc_matches = []
        ql = q.lower()
        for skey, sdata in PUC_STREAMS.items():
            for comb in sdata["combinations"]:
                blob = f"{comb['code']} {comb['full_form']} {comb['careers']} {comb['what_you_learn']}".lower()
                if ql in blob:
                    puc_matches.append({"stream": skey, "stream_title": sdata["short_name"], **comb})
        diploma_matches = [d for d in DIPLOMA_BRANCHES if ql in f"{d['name']} {d['subjects']} {d['jobs']}".lower()]
        iti_matches = [t for t in ITI_TRADES if ql in f"{t['name']} {t['practical']} {t['jobs']}".lower()]
        return dict(
            courses=courses, careers=careers, exams=exams, colleges=colleges,
            scholarships=scholarships, puc_matches=puc_matches,
            diploma_matches=diploma_matches, iti_matches=iti_matches,
        )

    @app.route("/search")
    def search():
        q = request.args.get("q", "").strip()
        results = perform_search(q) if q else None
        total = sum(len(v) for v in results.values()) if results else 0
        return render_template("search.html", q=q, results=results, total=total)

    @app.route("/api/search")
    def api_search():
        q = request.args.get("q", "").strip()
        if len(q) < 2:
            return jsonify({"items": []})
        res = perform_search(q)
        items = []
        for c in res["courses"][:4]:
            items.append({"type": "Course", "title": c.title, "url": url_for("course_detail", slug=c.slug)})
        for cr in res["careers"][:3]:
            items.append({"type": "Career", "title": cr.title, "url": url_for("career_detail", slug=cr.slug)})
        for ex in res["exams"][:3]:
            items.append({"type": "Exam", "title": f"{ex.short_name} — {ex.name}", "url": url_for("exams") + f"#{ex.slug}"})
        for col in res["colleges"][:3]:
            items.append({"type": "College", "title": f"{col.name} ({col.district})", "url": url_for("colleges") + f"?course={q}"})
        for sc in res["scholarships"][:2]:
            items.append({"type": "Scholarship", "title": sc.title, "url": url_for("scholarships")})
        return jsonify({"items": items[:12]})

    # ---------- Bookmark API ----------
    @app.route("/api/bookmark", methods=["POST"])
    def toggle_bookmark():
        user = current_user()
        if not user:
            return jsonify({"ok": False, "error": "auth_required", "login_url": url_for("login")}), 401
        data = request.get_json(silent=True) or {}
        item_type = data.get("item_type")
        try:
            item_id = int(data.get("item_id", 0))
        except (TypeError, ValueError):
            return jsonify({"ok": False, "error": "invalid_item"}), 400
        if item_type not in ("course", "career") or item_id <= 0:
            return jsonify({"ok": False, "error": "invalid_item"}), 400
        existing = Bookmark.query.filter_by(user_id=user.id, item_type=item_type, item_id=item_id).first()
        if existing:
            db.session.delete(existing)
            db.session.commit()
            return jsonify({"ok": True, "saved": False})
        db.session.add(Bookmark(user_id=user.id, item_type=item_type, item_id=item_id))
        db.session.commit()
        return jsonify({"ok": True, "saved": True})

    # ---------- Authentication ----------
    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            email = request.form.get("email", "").strip().lower()
            password = request.form.get("password", "")
            user = User.query.filter_by(email=email).first()
            if user and user.check_password(password):
                session["user_id"] = user.id
                flash(f"Welcome back, {user.full_name}!", "success")
                next_arg = request.args.get("next", "")
                if next_arg.startswith("/") and not next_arg.startswith("//"):
                    next_url = next_arg
                else:
                    next_url = url_for("admin_dashboard") if user.role == "admin" else url_for("student_dashboard")
                return redirect(next_url)
            flash("Invalid email or password.", "error")
        return render_template("auth/login.html")

    @app.route("/register", methods=["GET", "POST"])
    def register():
        if request.method == "POST":
            full_name = request.form.get("full_name", "").strip()
            email = request.form.get("email", "").strip().lower()
            password = request.form.get("password", "")
            stage = request.form.get("current_stage", "10th / SSLC")
            district = request.form.get("district", "Bengaluru Urban")

            if not full_name or not email or len(password) < 6:
                flash("Please provide your name, valid email, and password (min 6 characters).", "error")
            elif User.query.filter_by(email=email).first():
                flash("An account with this email already exists. Please sign in.", "warning")
                return redirect(url_for("login"))
            else:
                user = User(
                    full_name=full_name,
                    email=email,
                    role="student",
                    current_stage=stage,
                    district=district,
                )
                user.set_password(password)
                db.session.add(user)
                db.session.commit()
                session["user_id"] = user.id
                flash("Account created! Welcome to Youth Mentoring Programs.", "success")
                return redirect(url_for("student_dashboard"))
        return render_template("auth/register.html")

    @app.route("/logout")
    def logout():
        session.clear()
        flash("You have been signed out safely.", "success")
        return redirect(url_for("index"))

    # ---------- Student Dashboard ----------
    @app.route("/dashboard", methods=["GET", "POST"])
    @login_required
    def student_dashboard():
        user = current_user()
        if request.method == "POST":
            user.current_stage = request.form.get("current_stage", user.current_stage)
            user.district = request.form.get("district", user.district)
            db.session.commit()
            flash("Profile updated.", "success")
            return redirect(url_for("student_dashboard"))

        bms = Bookmark.query.filter_by(user_id=user.id).all()
        saved_courses = [db.session.get(Course, b.item_id) for b in bms if b.item_type == "course"]
        saved_courses = [c for c in saved_courses if c]
        saved_careers = [db.session.get(Career, b.item_id) for b in bms if b.item_type == "career"]
        saved_careers = [c for c in saved_careers if c]
        my_enquiries = MentorEnquiry.query.filter(
            or_(MentorEnquiry.user_id == user.id, MentorEnquiry.email == user.email)
        ).order_by(MentorEnquiry.id.desc()).all()
        return render_template(
            "student_dashboard.html",
            saved_courses=saved_courses,
            saved_careers=saved_careers,
            my_enquiries=my_enquiries,
        )

    # ---------- Admin Dashboard (Full Content Management) ----------
    @app.route("/admin")
    @admin_required
    def admin_dashboard():
        tab = request.args.get("tab", "courses")
        return render_template(
            "admin_dashboard.html",
            tab=tab,
            courses=Course.query.order_by(Course.id.desc()).all(),
            colleges=College.query.order_by(College.id.desc()).all(),
            exams=EntranceExam.query.order_by(EntranceExam.id.desc()).all(),
            scholarships=Scholarship.query.order_by(Scholarship.id.desc()).all(),
            careers=Career.query.order_by(Career.id.desc()).all(),
            enquiries=MentorEnquiry.query.order_by(MentorEnquiry.id.desc()).all(),
            site_contents=SiteContent.query.order_by(SiteContent.id.asc()).all(),
        )

    @app.route("/admin/course/save", methods=["POST"])
    @admin_required
    def admin_save_course():
        cid = request.form.get("id")
        title = request.form.get("title", "").strip()
        if not title:
            flash("Course title is required.", "error")
            return redirect(url_for("admin_dashboard", tab="courses"))
        course = db.session.get(Course, int(cid)) if cid else Course()
        if not cid:
            base_slug = slugify(title)
            course.slug = base_slug if not Course.query.filter_by(slug=base_slug).first() else f"{base_slug}-{Course.query.count()+1}"
        course.title = title
        course.level = request.form.get("level", "After 12th")
        course.stream = request.form.get("stream", "Science")
        course.category = request.form.get("category", "General")
        course.duration = request.form.get("duration", "3 Years")
        course.difficulty = request.form.get("difficulty", "Moderate")
        course.description = request.form.get("description", "")
        course.eligibility = request.form.get("eligibility", "")
        course.admission_procedure = request.form.get("admission_procedure", "")
        course.entrance_exams = request.form.get("entrance_exams", "")
        course.subjects_overview = request.form.get("subjects_overview", "")
        course.approx_fees = request.form.get("approx_fees", "")
        course.college_options = request.form.get("college_options", "")
        course.career_opportunities = request.form.get("career_opportunities", "")
        course.salary_range = request.form.get("salary_range", "")
        course.higher_education = request.form.get("higher_education", "")
        course.pros_cons = request.form.get("pros_cons", "Pros: Verified pathway || Cons: Check institution rules")
        course.image_path = request.form.get("image_path") or "/static/images/course-engineering.jpg"
        course.official_source = request.form.get("official_source", "UGC / AICTE")
        course.source_url = request.form.get("source_url", "https://www.ugc.gov.in/")
        course.last_verified = request.form.get("last_verified", "December 2026")
        course.is_featured = bool(request.form.get("is_featured"))
        db.session.add(course)
        db.session.commit()
        flash("Course saved successfully.", "success")
        return redirect(url_for("admin_dashboard", tab="courses"))

    @app.route("/admin/course/delete/<int:cid>", methods=["POST"])
    @admin_required
    def admin_delete_course(cid):
        obj = db.session.get(Course, cid)
        if obj:
            db.session.delete(obj)
            db.session.commit()
            flash("Course removed.", "success")
        return redirect(url_for("admin_dashboard", tab="courses"))

    @app.route("/admin/college/save", methods=["POST"])
    @admin_required
    def admin_save_college():
        cid = request.form.get("id")
        col = db.session.get(College, int(cid)) if cid else College()
        col.name = request.form.get("name", "").strip()
        col.state = request.form.get("state", "Karnataka")
        col.district = request.form.get("district", "Bengaluru Urban")
        col.institution_type = request.form.get("institution_type", "Government")
        col.courses_offered = request.form.get("courses_offered", "")
        col.eligibility = request.form.get("eligibility", "")
        col.admission_procedure = request.form.get("admission_procedure", "")
        col.approx_fees = request.form.get("approx_fees", "")
        col.budget_band = request.form.get("budget_band", "Moderate")
        col.accreditation = request.form.get("accreditation", "")
        col.facilities = request.form.get("facilities", "")
        col.official_website = request.form.get("official_website", "")
        col.last_verified = request.form.get("last_verified", "December 2026")
        db.session.add(col)
        db.session.commit()
        flash("College saved successfully.", "success")
        return redirect(url_for("admin_dashboard", tab="colleges"))

    @app.route("/admin/college/delete/<int:cid>", methods=["POST"])
    @admin_required
    def admin_delete_college(cid):
        obj = db.session.get(College, cid)
        if obj:
            db.session.delete(obj)
            db.session.commit()
            flash("College removed.", "success")
        return redirect(url_for("admin_dashboard", tab="colleges"))

    @app.route("/admin/exam/save", methods=["POST"])
    @admin_required
    def admin_save_exam():
        eid = request.form.get("id")
        ex = db.session.get(EntranceExam, int(eid)) if eid else EntranceExam()
        name = request.form.get("name", "").strip()
        if not eid:
            base = slugify(name)
            ex.slug = base if not EntranceExam.query.filter_by(slug=base).first() else f"{base}-{EntranceExam.query.count()+1}"
        ex.name = name
        ex.short_name = request.form.get("short_name", name[:20])
        ex.level = request.form.get("level", "National")
        ex.conducting_body = request.form.get("conducting_body", "")
        ex.purpose = request.form.get("purpose", "")
        ex.eligibility = request.form.get("eligibility", "")
        ex.subjects = request.form.get("subjects", "")
        ex.exam_structure = request.form.get("exam_structure", "")
        ex.application_process = request.form.get("application_process", "")
        ex.preparation_guidance = request.form.get("preparation_guidance", "")
        ex.official_website = request.form.get("official_website", "")
        ex.last_verified = request.form.get("last_verified", "December 2026")
        db.session.add(ex)
        db.session.commit()
        flash("Entrance exam saved.", "success")
        return redirect(url_for("admin_dashboard", tab="exams"))

    @app.route("/admin/exam/delete/<int:eid>", methods=["POST"])
    @admin_required
    def admin_delete_exam(eid):
        obj = db.session.get(EntranceExam, eid)
        if obj:
            db.session.delete(obj)
            db.session.commit()
            flash("Entrance exam deleted.", "success")
        return redirect(url_for("admin_dashboard", tab="exams"))

    @app.route("/admin/scholarship/save", methods=["POST"])
    @admin_required
    def admin_save_scholarship():
        sid = request.form.get("id")
        sc = db.session.get(Scholarship, int(sid)) if sid else Scholarship()
        sc.title = request.form.get("title", "").strip()
        sc.provider = request.form.get("provider", "")
        sc.category = request.form.get("category", "State")
        sc.eligibility = request.form.get("eligibility", "")
        sc.benefit_summary = request.form.get("benefit_summary", "")
        sc.required_documents = request.form.get("required_documents", "")
        sc.application_process = request.form.get("application_process", "")
        sc.typical_window = request.form.get("typical_window", "")
        sc.official_website = request.form.get("official_website", "")
        sc.last_verified = request.form.get("last_verified", "December 2026")
        db.session.add(sc)
        db.session.commit()
        flash("Scholarship saved.", "success")
        return redirect(url_for("admin_dashboard", tab="scholarships"))

    @app.route("/admin/scholarship/delete/<int:sid>", methods=["POST"])
    @admin_required
    def admin_delete_scholarship(sid):
        obj = db.session.get(Scholarship, sid)
        if obj:
            db.session.delete(obj)
            db.session.commit()
            flash("Scholarship removed.", "success")
        return redirect(url_for("admin_dashboard", tab="scholarships"))

    @app.route("/admin/career/save", methods=["POST"])
    @admin_required
    def admin_save_career():
        crid = request.form.get("id")
        cr = db.session.get(Career, int(crid)) if crid else Career()
        title = request.form.get("title", "").strip()
        if not crid:
            base = slugify(title)
            cr.slug = base if not Career.query.filter_by(slug=base).first() else f"{base}-{Career.query.count()+1}"
        cr.title = title
        cr.category = request.form.get("category", "Engineering")
        cr.summary = request.form.get("summary", "")
        cr.what_it_involves = request.form.get("what_it_involves", "")
        cr.required_qualifications = request.form.get("required_qualifications", "")
        cr.relevant_courses = request.form.get("relevant_courses", "")
        cr.necessary_skills = request.form.get("necessary_skills", "")
        cr.entrance_exams = request.form.get("entrance_exams", "")
        cr.employment_opportunities = request.form.get("employment_opportunities", "")
        cr.salary_range = request.form.get("salary_range", "")
        cr.future_growth = request.form.get("future_growth", "")
        cr.how_to_enter = request.form.get("how_to_enter", "")
        cr.image_path = request.form.get("image_path") or "/static/images/hero-students.jpg"
        cr.official_source = request.form.get("official_source", "National Career Service")
        cr.last_verified = request.form.get("last_verified", "December 2026")
        db.session.add(cr)
        db.session.commit()
        flash("Career guide published.", "success")
        return redirect(url_for("admin_dashboard", tab="careers"))

    @app.route("/admin/career/delete/<int:crid>", methods=["POST"])
    @admin_required
    def admin_delete_career(crid):
        obj = db.session.get(Career, crid)
        if obj:
            db.session.delete(obj)
            db.session.commit()
            flash("Career guide removed.", "success")
        return redirect(url_for("admin_dashboard", tab="careers"))

    @app.route("/admin/enquiry/reply/<int:qid>", methods=["POST"])
    @admin_required
    def admin_reply_enquiry(qid):
        enq = db.session.get(MentorEnquiry, qid)
        if enq:
            enq.mentor_reply = request.form.get("mentor_reply", "").strip()
            enq.status = "Answered" if enq.mentor_reply else "Pending"
            db.session.commit()
            flash("Mentor reply saved and published.", "success")
        return redirect(url_for("admin_dashboard", tab="enquiries"))

    @app.route("/admin/content/save", methods=["POST"])
    @admin_required
    def admin_save_content():
        key = request.form.get("content_key", "").strip()
        sc = SiteContent.query.filter_by(content_key=key).first()
        if sc:
            sc.title = request.form.get("title", sc.title)
            sc.body = request.form.get("body", sc.body)
            db.session.commit()
            flash("Website content updated.", "success")
        return redirect(url_for("admin_dashboard", tab="content"))

    # ---------- Static Informational Pages ----------
    @app.route("/about")
    def about():
        about_block = SiteContent.query.filter_by(content_key="about_mission").first()
        return render_template("pages/about.html", about_block=about_block)

    @app.route("/faq")
    def faq():
        return render_template("pages/faq.html", faqs=FAQS)

    @app.route("/contact", methods=["GET", "POST"])
    def contact():
        if request.method == "POST":
            name = request.form.get("name", "").strip()
            email = request.form.get("email", "").strip()
            subject = request.form.get("subject", "General Enquiry").strip()
            message = request.form.get("message", "").strip()
            if not name or not email or not message:
                flash("Please complete all required fields.", "error")
            else:
                db.session.add(MentorEnquiry(
                    user_id=current_user().id if current_user() else None,
                    student_name=name,
                    email=email,
                    education_stage="Contact Form",
                    topic=subject,
                    question=message,
                    status="Pending",
                ))
                db.session.commit()
                flash("Thank you! Your message has been received by our mentoring team.", "success")
                return redirect(url_for("contact"))
        return render_template("pages/contact.html")

    return app


app = create_app()

if __name__ == "__main__":
    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", 5000))
    app.run(host=host, port=port, debug=False)
