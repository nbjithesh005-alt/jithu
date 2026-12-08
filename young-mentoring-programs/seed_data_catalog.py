"""
Structured educational curriculum guides for Karnataka & India.
All information is sourced from official boards (Karnataka PUE, DTE Karnataka, DGT/NCVT,
NIOS, UGC, AICTE, NTA, KEA) and distinguishes official eligibility from general guidance.
Last Verified: December 2026
"""

PUC_STREAMS = {
    "science": {
        "slug": "science",
        "title": "PUC Science Stream (11th & 12th)",
        "short_name": "Science",
        "tagline": "Gateway to Engineering, Medicine, Pure Sciences, Technology, Agriculture, and Defence.",
        "image": "/static/images/puc-science.jpg",
        "intro": (
            "Under the Department of Pre-University Education (PUE), Karnataka, the Science stream is a 2-year "
            "higher secondary program (1st PUC and 2nd PUC) totaling 600 marks: 200 marks for two languages "
            "(English compulsory + one second language such as Kannada, Sanskrit, Hindi, Urdu, French, etc.) "
            "and 400 marks for four core Science subjects."
        ),
        "eligibility": (
            "Pass in SSLC / Class 10 or equivalent recognized board (KSEAB, CBSE, ICSE, NIOS) with Science and "
            "Mathematics. Individual PU colleges may set merit cutoffs based on SSLC marks."
        ),
        "advantages": [
            "Keeps almost every career door open — Science students can also switch to Commerce, Law, Management, or Arts degrees after 2nd PUC.",
            "Direct eligibility for premier national and state exams like KCET, JEE, NEET, NATA, NDA (Air Force/Navy), and IISER IAT.",
            "Builds strong analytical, quantitative, experimental, and problem-solving skills."
        ],
        "disadvantages": [
            "High academic workload with 3–4 hours of daily self-study plus laboratory practicals.",
            "Preparing simultaneously for board exams and competitive exams (JEE/NEET/KCET) can cause stress without time management.",
            "Requires steady comfort with mathematical derivations, scientific concepts, and numerical problem-solving."
        ],
        "skills_required": [
            "Logical & mathematical reasoning",
            "Scientific curiosity & lab observation",
            "Consistent daily study discipline",
            "Analytical problem solving"
        ],
        "misconceptions": [
            {
                "myth": "Science is only for becoming a Doctor or Engineer.",
                "reality": "Science opens doors to Architecture, Data Science, Biotechnology, Agriculture, Aviation, Defence (NDA), Pure Research (IISc/IISER), Pharmacy, Allied Health, Law, and Management."
            },
            {
                "myth": "Taking PCMB automatically guarantees both medical and engineering seats easily.",
                "reality": "PCMB keeps both options open, but preparing for both NEET (Biology focus) and JEE/KCET (Maths focus) requires deliberate planning."
            },
            {
                "myth": "Without Computer Science in PUC, you cannot study Engineering or BCA.",
                "reality": "Engineering (BE/BTech) requires Physics and Mathematics — Computer Science is helpful but not mandatory for B.E. CSE admission."
            }
        ],
        "after_2nd_puc": [
            "B.E. / B.Tech (Engineering)", "MBBS / BDS / AYUSH", "B.Sc. / B.Sc. (Hons)", "BCA",
            "B.Arch (Architecture)", "B.Pharm / D.Pharm", "B.Sc. Nursing & Allied Health", "B.Sc. Agriculture & Forestry",
            "Biotechnology & Genetics", "Integrated BS-MS (IISER/IISc)", "NDA (Army, Navy, Air Force)"
        ],
        "entrance_exams": ["KCET", "COMEDK UGET", "JEE Main & Advanced", "NEET UG", "NATA", "CUET UG", "UPSC NDA"],
        "combinations": [
            {
                "code": "PCMB",
                "full_form": "Physics, Chemistry, Mathematics, Biology",
                "subjects": [
                    {"name": "Physics", "contains": "Mechanics, Thermodynamics, Optics, Electrostatics, Current Electricity, Magnetism, Modern Physics, Semiconductors."},
                    {"name": "Chemistry", "contains": "Atomic Structure, Chemical Bonding, Thermodynamics, Equilibrium, Organic Reactions, Electrochemistry, Biomolecules."},
                    {"name": "Mathematics", "contains": "Sets, Trigonometry, Matrices, Calculus (Limits, Derivatives, Integrals), Vectors, 3D Geometry, Probability."},
                    {"name": "Biology", "contains": "Plant & Human Physiology, Cell Biology, Genetics, Evolution, Biotechnology, Ecology & Biodiversity."}
                ],
                "what_you_learn": "Complete foundation across physical sciences, quantitative mathematics, and life sciences.",
                "difficulty": "High (requires balancing Maths problem sets and Biology terminology)",
                "skills_gained": "Quantitative modeling, laboratory titration/dissection, analytical & diagnostic thinking.",
                "who_should_choose": "Students undecided between Medical/Life Sciences and Engineering/Tech, or aiming for Biotechnology, Biomedical Engineering, or Agriculture.",
                "careers": "Doctor, Software/Biomedical Engineer, Biotechnologist, Pharmacist, Agricultural Scientist, Research Scientist.",
                "higher_ed": "MBBS, BDS, B.E./B.Tech, B.Sc. Agriculture, B.Pharm, B.Sc. Nursing, B.Sc./Integrated M.Sc."
            },
            {
                "code": "PCMC",
                "full_form": "Physics, Chemistry, Mathematics, Computer Science",
                "subjects": [
                    {"name": "Physics", "contains": "Kinematics, Laws of Motion, Electromagnetism, Optics, Electronic Devices & Practical Lab experiments."},
                    {"name": "Chemistry", "contains": "Physical, Inorganic, and Organic Chemistry foundations & Volumetric/Salt analysis."},
                    {"name": "Mathematics", "contains": "Algebra, Calculus, Differential Equations, Linear Programming, Probability."},
                    {"name": "Computer Science", "contains": "Problem solving, Python programming, Data Structures (Stacks/Queues), SQL & Databases, Computer Networks."}
                ],
                "what_you_learn": "Core engineering sciences combined with programming logic, algorithms, and database design.",
                "difficulty": "Moderate to High (very high synergy between Maths and Computer Science)",
                "skills_gained": "Coding in Python/SQL, algorithmic thinking, numerical computation, circuit & hardware logic.",
                "who_should_choose": "Students clear about Engineering, Computer Science, AI/Data Science, BCA, Architecture, or Defence technical wings.",
                "careers": "Software Engineer, AI/ML Engineer, Cybersecurity Analyst, Data Scientist, Mechanical/Civil Engineer, Architect.",
                "higher_ed": "B.E./B.Tech, BCA, B.Sc. Computer Science/Data Science, B.Arch, NDA."
            },
            {
                "code": "PCMS",
                "full_form": "Physics, Chemistry, Mathematics, Statistics",
                "subjects": [
                    {"name": "Physics", "contains": "Core mechanics, waves, electricity, magnetism, optics, and modern physics."},
                    {"name": "Chemistry", "contains": "Physical, organic, and inorganic chemistry principles."},
                    {"name": "Mathematics", "contains": "Calculus, vectors, matrices, determinants, and differential equations."},
                    {"name": "Statistics", "contains": "Data collection, probability distributions, correlation, regression, index numbers, statistical inference."}
                ],
                "what_you_learn": "Physical sciences paired with deep statistical analysis and quantitative data modeling.",
                "difficulty": "Moderate to High (heavily mathematical and analytical)",
                "skills_gained": "Statistical inference, probability modeling, risk estimation, quantitative forecasting.",
                "who_should_choose": "Students interested in Data Science, Actuarial Science, Quantitative Finance, Economics, or Engineering.",
                "careers": "Data Scientist, Actuary, Statistician, Quantitative Analyst, Engineer, Economist.",
                "higher_ed": "B.Stat/B.Math (ISI), B.Tech, B.Sc. Statistics/Data Science, B.Sc. Economics, Actuarial certifications."
            },
            {
                "code": "PCME",
                "full_form": "Physics, Chemistry, Mathematics, Electronics",
                "subjects": [
                    {"name": "Physics", "contains": "Mechanics, electromagnetism, semiconductors, optics, atomic & nuclear physics."},
                    {"name": "Chemistry", "contains": "Material chemistry, electrochemistry, chemical kinetics, organic chemistry."},
                    {"name": "Mathematics", "contains": "Calculus, trigonometry, matrices, probability, linear algebra."},
                    {"name": "Electronics", "contains": "Electronic components, diodes, transistors, digital logic gates, microprocessors, communication systems."}
                ],
                "what_you_learn": "Strong hardware, circuit design, digital logic, and semiconductor fundamentals.",
                "difficulty": "Moderate to High",
                "skills_gained": "Circuit troubleshooting, breadboard prototyping, digital logic design, instrumentation.",
                "who_should_choose": "Students passionate about Robotics, Embedded Systems, VLSI, IoT, Telecom, and Electrical/ECE Engineering.",
                "careers": "VLSI Engineer, Embedded Systems Developer, Robotics Engineer, Telecom Engineer, Avionics Specialist.",
                "higher_ed": "B.E./B.Tech (ECE, EEE, Robotics, Mechatronics), B.Sc. Electronics, NDA."
            }
        ],
        "source": "Department of Pre-University Education (PUE), Karnataka — pue.karnataka.gov.in",
        "last_verified": "December 2026"
    },
    "commerce": {
        "slug": "commerce",
        "title": "PUC Commerce Stream (11th & 12th)",
        "short_name": "Commerce",
        "tagline": "Gateway to Chartered Accountancy, Finance, Management, Banking, Law, Economics, and Entrepreneurship.",
        "image": "/static/images/puc-commerce.svg",
        "intro": (
            "The Karnataka PUE Commerce stream builds expertise in accounting, business operations, economics, "
            "corporate governance, and quantitative decision-making. Students take two languages (200 marks) "
            "plus four core Commerce subjects (400 marks)."
        ),
        "eligibility": (
            "Pass in SSLC / Class 10 or equivalent recognized board. Basic Mathematics or strong numerical comfort "
            "is helpful for Accountancy, Statistics, and CA/CMA paths."
        ),
        "advantages": [
            "Direct alignment with high-value professional credentials like CA, CS, CMA, CFA, and MBA.",
            "Lower barrier to starting early entrepreneurial ventures or part-time accounting/digital internships.",
            "Eligible for Integrated Law (CLAT), Economics Honours, BBA, BCA (with Maths/CS in many universities), and Civil Services."
        ],
        "disadvantages": [
            "Cannot pursue core Engineering (BE/BTech), Medicine (MBBS), or Architecture (BArch) where Physics/Maths are mandatory.",
            "Professional courses like CA have low pass percentages and require sustained commitment after 2nd PUC."
        ],
        "skills_required": [
            "Numerical accuracy & financial logic",
            "Business awareness & communication",
            "Structured reading & legal comprehension",
            "Spreadsheet and analytical thinking"
        ],
        "misconceptions": [
            {
                "myth": "Commerce is only for students who could not get Science seats.",
                "reality": "Many top academic scorers deliberately choose Commerce to pursue CA, Investment Banking, Economics at top universities, Corporate Law, and Management."
            },
            {
                "myth": "Commerce students cannot enter the IT industry.",
                "reality": "Students with CEBA or SEBA can pursue BCA, B.Sc. IT/Data Analytics (depending on university math rules), FinTech, Business Analytics, and Product Management."
            }
        ],
        "after_2nd_puc": [
            "B.Com / B.Com (Hons)", "BBA / BMS", "Chartered Accountancy (CA)", "Company Secretary (CS)",
            "Cost & Management Accountant (CMA)", "B.A./B.Sc. Economics", "Integrated Law (BBA LLB / BA LLB)",
            "BCA (subject to university eligibility)", "BHM (Hotel Management)", "BBA Aviation"
        ],
        "entrance_exams": ["CA Foundation (ICAI)", "CSEET (ICSI)", "CMA Foundation (ICMAI)", "CUET UG", "CLAT", "IPMAT / SET"],
        "combinations": [
            {
                "code": "CEBA",
                "full_form": "Computer Science, Economics, Business Studies, Accountancy",
                "subjects": [
                    {"name": "Computer Science", "contains": "Problem solving, Python programming, DBMS & SQL, Networking, Web technologies."},
                    {"name": "Economics", "contains": "Microeconomics, Macroeconomics, Statistics for Economics, Indian Economic Development."},
                    {"name": "Business Studies", "contains": "Nature of business, forms of organization, management principles, marketing, finance, consumer protection."},
                    {"name": "Accountancy", "contains": "Accounting principles, journal & ledger, trial balance, financial statements, partnership & company accounts."}
                ],
                "what_you_learn": "Modern business and financial accounting integrated with programming and database skills.",
                "difficulty": "Moderate",
                "skills_gained": "Financial reporting, Python/SQL automation, economic analysis, business management.",
                "who_should_choose": "Commerce students who also want tech skills for FinTech, Business Analytics, BCA, or E-Commerce.",
                "careers": "Financial Analyst, FinTech Specialist, Business Analyst, Chartered Accountant, Software/ERP Consultant.",
                "higher_ed": "B.Com, BBA, BCA, CA, CS, Economics Honours, BBA LLB."
            },
            {
                "code": "SEBA",
                "full_form": "Statistics, Economics, Business Studies, Accountancy",
                "subjects": [
                    {"name": "Statistics", "contains": "Probability, distributions, sampling, hypothesis testing, correlation, regression, time series."},
                    {"name": "Economics", "contains": "Demand/supply, market structures, national income, money & banking, fiscal policy."},
                    {"name": "Business Studies", "contains": "Organizational structure, HR, marketing, financial markets, entrepreneurship."},
                    {"name": "Accountancy", "contains": "Double-entry bookkeeping, depreciation, partnership accounts, corporate balance sheets, cash flow."}
                ],
                "what_you_learn": "Strong quantitative finance, statistical forecasting, and corporate accounting.",
                "difficulty": "Moderate (math-intensive via Statistics)",
                "skills_gained": "Statistical modeling, quantitative risk analysis, accounting precision, data interpretation.",
                "who_should_choose": "Students aiming for CA, Actuarial Science, Data Analytics, Banking, or Economics Honours.",
                "careers": "Chartered Accountant, Actuary, Investment Banker, Risk Analyst, Economist, Corporate Treasurer.",
                "higher_ed": "CA, CMA, B.Com (Hons), B.Sc. Economics/Statistics, BBA Finance, Actuarial exams."
            },
            {
                "code": "HEBA",
                "full_form": "History, Economics, Business Studies, Accountancy",
                "subjects": [
                    {"name": "History", "contains": "Ancient, medieval, modern Indian & Karnataka history, constitutional & socio-economic evolution."},
                    {"name": "Economics", "contains": "Economic theory, Indian economy, public finance, international trade."},
                    {"name": "Business Studies", "contains": "Enterprise management, business ethics, trade, and finance."},
                    {"name": "Accountancy", "contains": "Core financial & corporate accounting."}
                ],
                "what_you_learn": "Blend of historical-policy context with commercial and financial expertise.",
                "difficulty": "Moderate",
                "skills_gained": "Policy comprehension, financial literacy, essay writing, legal-commercial reasoning.",
                "who_should_choose": "Students eyeing Corporate Law, Civil Services (UPSC/KPSC), Public Policy, or General Management.",
                "careers": "Corporate Lawyer, Civil Servant (IAS/KAS), Company Secretary, Bank Officer, Policy Analyst.",
                "higher_ed": "BBA LLB / BA LLB, B.Com, CS, BA Economics, MBA."
            },
            {
                "code": "BEBA",
                "full_form": "Basic Mathematics, Economics, Business Studies, Accountancy",
                "subjects": [
                    {"name": "Basic Mathematics", "contains": "Matrices, determinants, logarithms, permutations, financial math (annuities, compound interest), calculus basics."},
                    {"name": "Economics", "contains": "Micro & macroeconomics, Indian economic indicators."},
                    {"name": "Business Studies", "contains": "Management functions, marketing, capital markets."},
                    {"name": "Accountancy", "contains": "Financial & corporate accounting standards."}
                ],
                "what_you_learn": "Commerce foundation reinforced with applied mathematical tools used in CA and Finance.",
                "difficulty": "Moderate",
                "skills_gained": "Quantitative aptitude, interest/annuity math, accounting, market evaluation.",
                "who_should_choose": "Students targeting CA Foundation, CUET Maths-required Economics/BMS degrees, or Banking.",
                "careers": "Chartered Accountant, Financial Planner, Investment Analyst, Management Consultant.",
                "higher_ed": "CA, B.Com (Hons), BMS/BBA, B.A. (Hons) Economics."
            }
        ],
        "source": "Department of Pre-University Education (PUE), Karnataka — pue.karnataka.gov.in",
        "last_verified": "December 2026"
    },
    "arts": {
        "slug": "arts",
        "title": "PUC Arts / Humanities Stream (11th & 12th)",
        "short_name": "Arts & Humanities",
        "tagline": "Gateway to Law, Civil Services, Psychology, Journalism, Design, Public Policy, Social Work, and Academia.",
        "image": "/static/images/puc-arts.jpg",
        "intro": (
            "The Karnataka PUE Arts / Humanities stream explores human society, governance, law, culture, psychology, "
            "economics, and communication. It is the premier foundation for UPSC/KPSC Civil Services, Legal Studies, "
            "Media, Behavioural Sciences, and Creative Design."
        ),
        "eligibility": "Pass in SSLC / Class 10 or equivalent recognized board from any stream background.",
        "advantages": [
            "Direct syllabus overlap with UPSC Civil Services (CSE), KPSC KAS, and CLAT General Knowledge/Legal passages.",
            "Encourages critical writing, public speaking, policy debate, empathy, and creative expression.",
            "Lower rote calculation burden, allowing time for reading, internships, debate, or design portfolio building."
        ],
        "disadvantages": [
            "Not eligible for Science-specific technical degrees (B.E./B.Tech, MBBS, Pharmacy) or math-mandatory Economics at certain universities unless Mathematics/Economics is taken.",
            "Requires proactive career planning, internships, and postgraduate or competitive specialization for top salaries."
        ],
        "skills_required": [
            "Reading comprehension & critical writing",
            "Communication, debate & storytelling",
            "Empathy & social observation",
            "Research & synthesis"
        ],
        "misconceptions": [
            {
                "myth": "Arts has no high-paying or prestigious careers.",
                "reality": "Top corporate lawyers (NLSIU grads), IAS/IPS officers, clinical psychologists, UX researchers, economists, and media directors often come from Humanities backgrounds."
            },
            {
                "myth": "Arts is only memorizing dates.",
                "reality": "Modern humanities evaluate cause-and-effect policy analysis, constitutional interpretation, psychological research, and socio-economic arguments."
            }
        ],
        "after_2nd_puc": [
            "5-Year Integrated Law (BA LLB)", "B.A. (Hons) Psychology / Political Science / Sociology / History",
            "Bachelor of Journalism & Mass Communication (BJMC)", "B.Des (Design - NIFT/NID/UCEED)",
            "Bachelor of Social Work (BSW)", "BBA / BHM (Hospitality)", "4-Year Integrated B.Ed (ITEP)",
            "BA Languages & Literature"
        ],
        "entrance_exams": ["CLAT", "AILET", "CUET UG", "NID DAT / NIFT", "UCEED (open across streams)", "NCET (Integrated B.Ed)"],
        "combinations": [
            {
                "code": "HEPS",
                "full_form": "History, Economics, Political Science, Sociology",
                "subjects": [
                    {"name": "History", "contains": "World civilizations, Indian heritage, freedom movement, modern Karnataka history."},
                    {"name": "Economics", "contains": "Micro/macro concepts, poverty, employment, banking, Indian economic planning."},
                    {"name": "Political Science", "contains": "Indian Constitution, Parliamentary system, rights, international relations, public administration."},
                    {"name": "Sociology", "contains": "Social institutions, rural & urban society, social change, caste/gender/cultural studies."}
                ],
                "what_you_learn": "Comprehensive understanding of how societies, governments, constitutions, and economies operate.",
                "difficulty": "Moderate (reading and structured writing intensive)",
                "skills_gained": "Constitutional literacy, policy critique, essay & argument structuring, social research.",
                "who_should_choose": "Aspirants of UPSC/KPSC Civil Services, Law (CLAT), Journalism, Public Policy, and Social Sector leadership.",
                "careers": "IAS/IPS/KAS Officer, Advocate, Policy Analyst, Journalist, Academician, NGO Director.",
                "higher_ed": "BA LLB, BA (Hons) Political Science/History/Sociology, BJMC, BSW, MA, Master of Public Policy."
            },
            {
                "code": "HEPG",
                "full_form": "History, Economics, Political Science, Geography",
                "subjects": [
                    {"name": "History", "contains": "Indian & World historical transitions and heritage."},
                    {"name": "Economics", "contains": "Economic growth, trade, statistics, Indian economy."},
                    {"name": "Political Science", "contains": "Governance, constitutional law, geopolitics."},
                    {"name": "Geography", "contains": "Physical geography, climatology, cartography/GIS basics, human & economic geography."}
                ],
                "what_you_learn": "Geopolitics, environmental systems, spatial planning, and governance.",
                "difficulty": "Moderate",
                "skills_gained": "Map/spatial analysis, environmental awareness, geopolitical synthesis.",
                "who_should_choose": "Students interested in Civil Services, Urban Planning, Environmental Policy, GIS, or Tourism.",
                "careers": "Civil Servant, Urban/Regional Planner, GIS Analyst, Environmental Researcher, Tourism Manager.",
                "higher_ed": "BA Geography/Geopolitics, BA LLB, B.Plan (check math rules), MA Geography/GIS."
            },
            {
                "code": "HPPS / HEP-Psy",
                "full_form": "History / Economics, Political Science, Psychology, Sociology / Optional Language",
                "subjects": [
                    {"name": "Psychology", "contains": "Cognitive processes, human development, learning, memory, personality, mental health basics."},
                    {"name": "Political Science / Economics", "contains": "Governance, policy, or economic decision-making."},
                    {"name": "Sociology", "contains": "Group behaviour, family, social psychology, community dynamics."},
                    {"name": "Optional English / Kannada / History", "contains": "Literature appreciation, critical theory, or historical analysis."}
                ],
                "what_you_learn": "Human behaviour, mental health awareness, communication, and social systems.",
                "difficulty": "Moderate",
                "skills_gained": "Active listening, psychometric concepts, human behaviour analysis, empathetic communication.",
                "who_should_choose": "Students interested in Counselling Psychology, HR, UX Research, Teaching, Journalism, or Law.",
                "careers": "Clinical/Counselling Psychologist (after PG), HR Specialist, UX Researcher, Media Editor, Social Worker.",
                "higher_ed": "BA/B.Sc. Psychology, BSW, BJMC, BA LLB, MBA (HR)."
            }
        ],
        "source": "Department of Pre-University Education (PUE), Karnataka — pue.karnataka.gov.in",
        "last_verified": "December 2026"
    },
    "vocational": {
        "slug": "vocational",
        "title": "Vocational PUC & NSQF Career Tracks",
        "short_name": "Vocational PUC",
        "tagline": "Job-oriented 10+2 schooling blending academic languages with hands-on industry skills.",
        "image": "/static/images/course-cs.svg",
        "intro": (
            "Offered at select government and aided PU colleges and NSQF-aligned schools in Karnataka, Vocational "
            "courses (and Job-Oriented Courses / NSQF Level 3-4 programs) combine core academics with practical "
            "industry training in IT, Retail, Healthcare, Automobile, Electronics, or Banking."
        ),
        "eligibility": "Pass in SSLC / Class 10 from a recognized board.",
        "advantages": [
            "Early hands-on workplace readiness alongside a recognized Class 12 equivalent certificate.",
            "Lower academic theory pressure compared to pure Science; strong practical assessment component.",
            "Smooth transition into B.Voc degrees, Polytechnic lateral entry, or immediate entry-level employment."
        ],
        "disadvantages": [
            "Limited seat availability across districts compared to standard PCMB/CEBA/HEPS.",
            "May not fulfill Physics+Chemistry+Maths requirements for B.E./MBBS unless equivalent subjects are completed."
        ],
        "skills_required": ["Practical execution", "Workplace communication", "Digital or technical aptitude"],
        "misconceptions": [
            {
                "myth": "Vocational 10+2 students cannot pursue a degree.",
                "reality": "Recognized 10+2 vocational qualifications are eligible for B.Voc, BA, B.Com, BBA, and Polytechnic lateral-entry programs as per UGC/AICTE norms."
            }
        ],
        "after_2nd_puc": ["B.Voc (Bachelor of Vocation)", "BCA / BBA / B.Com", "Polytechnic Diploma Lateral Entry", "NAPS Apprenticeships"],
        "entrance_exams": ["CUET UG (for B.Voc / UG)", "University Merit Admissions"],
        "combinations": [
            {
                "code": "NSQF IT / ITES",
                "full_form": "Information Technology & IT-Enabled Services (Vocational)",
                "subjects": [
                    {"name": "Languages", "contains": "English + Second Language (Kannada/Hindi/etc.)."},
                    {"name": "IT Support & Networking", "contains": "PC hardware, OS troubleshooting, LAN setup, cybersecurity basics."},
                    {"name": "Web & Database Tools", "contains": "HTML/CSS, office productivity suites, CRM & SQL fundamentals."},
                    {"name": "Employability Skills", "contains": "Communication, workplace safety, entrepreneurship."}
                ],
                "what_you_learn": "Practical software, IT helpdesk, and office automation skills ready for immediate industry work.",
                "difficulty": "Easy to Moderate",
                "skills_gained": "IT troubleshooting, CRM operations, office automation, web basics.",
                "who_should_choose": "Students wanting rapid IT/office employability right after 12th alongside degree options.",
                "careers": "IT Support Associate, Junior Web Operator, Back-Office Analyst, Digital Service Executive.",
                "higher_ed": "B.Voc (IT/Software), BCA (check university math norms), Polytechnic Diploma."
            },
            {
                "code": "NSQF Healthcare / Retail / Auto",
                "full_form": "Applied Healthcare, Retail Management, or Automobile Servicing",
                "subjects": [
                    {"name": "Languages", "contains": "English + Regional/Second Language."},
                    {"name": "Domain Core", "contains": "Patient care & lab basics (Healthcare) OR Store ops & billing (Retail) OR Vehicle diagnostics (Auto)."},
                    {"name": "On-Job Training (OJT)", "contains": "Supervised internship in clinics, retail chains, or authorized service centers."},
                    {"name": "Entrepreneurship", "contains": "Small business accounting, customer service, safety compliance."}
                ],
                "what_you_learn": "Real workplace workflows through structured On-Job Training.",
                "difficulty": "Easy to Moderate",
                "skills_gained": "Customer handling, clinical/technical SOPs, safety compliance.",
                "who_should_choose": "Hands-on learners preferring practical environments over heavy theory exams.",
                "careers": "Allied Healthcare Assistant, Retail Team Lead, Automotive Service Technician, Small Business Owner.",
                "higher_ed": "B.Voc, Diploma in Nursing/Allied Health, BBA Retail, Polytechnic."
            }
        ],
        "source": "Karnataka PUE & NSQF / Ministry of Education — pue.karnataka.gov.in",
        "last_verified": "December 2026"
    }
}

DIPLOMA_BRANCHES = [
    {
        "name": "Diploma in Computer Science & Engineering (CSE)",
        "duration": "3 Years (6 Semesters)",
        "eligibility": "SSLC / Class 10 Pass with min 35% aggregate (DTE Karnataka merit based on SSLC Science & Maths).",
        "subjects": "C/Python Programming, Data Structures, DBMS, Computer Networks, Operating Systems, Web Development, Cloud & AI Basics (C-20/C-23 curriculum).",
        "practical": "Hands-on coding labs, mini-projects, 6th-semester industry internship/project.",
        "fees": "Govt/Aided: ~₹4,300–₹5,000/year | Private: ~₹20,000–₹42,000/year.",
        "jobs": "Junior Software Developer, IT Support Engineer, QA Tester, Network Technician (₹2.4–4.5 LPA starting).",
        "further_studies": "Direct 2nd-Year (3rd Sem) B.E./B.Tech via KEA DCET (10% lateral-entry quota), BCA, or Cloud/Cybersecurity certifications."
    },
    {
        "name": "Diploma in Mechanical Engineering",
        "duration": "3 Years (6 Semesters)",
        "eligibility": "SSLC / Class 10 Pass with min 35% aggregate.",
        "subjects": "Engineering Drawing, CAD/CAM, Thermodynamics, Strength of Materials, Manufacturing Processes, CNC Machining, Fluid Mechanics.",
        "practical": "Lathe/milling workshops, metrology lab, SolidWorks/AutoCAD drafting, industrial plant training.",
        "fees": "Govt/Aided: ~₹4,300–₹5,000/year | Private: ~₹20,000–₹40,000/year.",
        "jobs": "Production Supervisor, CAD Draftsman, CNC Programmer, Quality Control Inspector in Auto/Aerospace (HAL, Toyota, Bosch).",
        "further_studies": "Lateral-entry B.E. Mechanical/Industrial/Aerospace via DCET, KGTTI Post-Diploma in Tool & Die."
    },
    {
        "name": "Diploma in Civil Engineering",
        "duration": "3 Years (6 Semesters)",
        "eligibility": "SSLC / Class 10 Pass with min 35% aggregate.",
        "subjects": "Surveying, Building Materials, Concrete Technology, Structural Mechanics, Hydraulics, Estimation & Costing, AutoCAD Civil.",
        "practical": "Total Station surveying camp, soil & concrete testing labs, site supervision.",
        "fees": "Govt/Aided: ~₹4,300–₹5,000/year | Private: ~₹20,000–₹40,000/year.",
        "jobs": "Junior Engineer (PWD/Municipal/Railways), Site Engineer, Quantity Surveyor, Licensed Building Supervisor.",
        "further_studies": "Lateral-entry B.E. Civil Engineering via DCET, Construction Management certifications."
    },
    {
        "name": "Diploma in Electronics & Communication Engineering (ECE)",
        "duration": "3 Years (6 Semesters)",
        "eligibility": "SSLC / Class 10 Pass with min 35% aggregate.",
        "subjects": "Analog & Digital Electronics, Microcontrollers, Embedded C, PCB Design, Communication Systems, IoT Basics.",
        "practical": "Oscilloscope testing, PCB soldering & layout, Arduino/ARM microcontroller labs.",
        "fees": "Govt/Aided: ~₹4,300–₹5,000/year | Private: ~₹20,000–₹40,000/year.",
        "jobs": "Embedded Technician, PCB Testing Engineer, Telecom Field Engineer, Electronics Manufacturing QA.",
        "further_studies": "Lateral-entry B.E. ECE/EEE/Robotics via DCET, VLSI & IoT Post-Diploma programs."
    },
    {
        "name": "Diploma in Electrical & Electronics Engineering (EEE)",
        "duration": "3 Years (6 Semesters)",
        "eligibility": "SSLC / Class 10 Pass with min 35% aggregate.",
        "subjects": "Electrical Circuits, DC/AC Machines, Power Generation & Transmission, Switchgear & Protection, PLC Automation, EV Basics.",
        "practical": "Transformer & motor testing lab, domestic/industrial wiring, PLC & solar inverter labs.",
        "fees": "Govt/Aided: ~₹4,300–₹5,000/year | Private: ~₹20,000–₹40,000/year.",
        "jobs": "Junior Engineer (BESCOM/KPTCL/Railways), Substation Technician, Plant Maintenance Supervisor, Solar/EV Technician.",
        "further_studies": "Lateral-entry B.E. EEE/ECE via DCET, Electrical Supervisor Licensing."
    },
    {
        "name": "Diploma in Automobile Engineering",
        "duration": "3 Years (6 Semesters)",
        "eligibility": "SSLC / Class 10 Pass with min 35% aggregate.",
        "subjects": "IC Engines, Vehicle Chassis & Transmission, Automotive Electricals, EV Powertrains, Vehicle Diagnostics & Emission Norms.",
        "practical": "Engine dismantling/assembly, wheel alignment, OBD diagnostic scanning, dealership service internship.",
        "fees": "Govt/Aided: ~₹4,300–₹5,000/year | Private: ~₹20,000–₹40,000/year.",
        "jobs": "Service Advisor, EV/Auto Diagnostics Specialist, Production Line Engineer, Fleet Maintenance Officer.",
        "further_studies": "Lateral-entry B.E. Automobile/Mechanical via DCET."
    },
    {
        "name": "Diploma in Mechatronics & Robotics",
        "duration": "3 Years (6 Semesters)",
        "eligibility": "SSLC / Class 10 Pass with min 35% aggregate.",
        "subjects": "Mechanics, Sensors & Actuators, Hydraulics & Pneumatics, PLC/SCADA, Industrial Robotics, Embedded Control.",
        "practical": "Pneumatic automation rigs, robotic arm programming, Industry 4.0 labs (also offered at KGTTI/NTTF).",
        "fees": "Govt/Aided: ~₹4,500–₹15,000/year | Specialized/Private: ~₹25,000–₹65,000/year.",
        "jobs": "Automation Technician, Robotics Maintenance Engineer, Mechatronics Specialist in smart factories.",
        "further_studies": "Lateral-entry B.E. Mechatronics/Robotics/ECE/Mechanical via DCET."
    },
    {
        "name": "Diploma in Chemical Engineering",
        "duration": "3 Years (6 Semesters)",
        "eligibility": "SSLC / Class 10 Pass with min 35% aggregate.",
        "subjects": "Fluid Flow, Heat & Mass Transfer, Chemical Reaction Engineering, Process Instrumentation, Industrial Safety & Petrochemicals.",
        "practical": "Unit operations lab, titration & process control simulations, refinery/pharma plant visits.",
        "fees": "Govt/Aided: ~₹4,300–₹5,000/year | Private: ~₹20,000–₹40,000/year.",
        "jobs": "Process Plant Operator, Pharma Production Technician, Water Treatment & Petrochemical Technician (MRPL, Biocon).",
        "further_studies": "Lateral-entry B.E. Chemical/Biotechnology Engineering via DCET."
    },
    {
        "name": "Diploma in Architecture / Architectural Assistantship",
        "duration": "3 Years (6 Semesters)",
        "eligibility": "SSLC / Class 10 Pass with min 35% aggregate.",
        "subjects": "Architectural Drawing, Building Construction, History of Architecture, 2D/3D CAD & BIM (Revit), Model Making, Landscape Basics.",
        "practical": "Studio drafting, physical scale modeling, BIM software projects, architecture firm internship.",
        "fees": "Govt/Aided: ~₹4,300–₹5,000/year | Private: ~₹25,000–₹45,000/year.",
        "jobs": "Architectural Draftsman, 3D Visualizer, Interior Design Assistant, BIM Modeler.",
        "further_studies": "B.Arch (via NATA eligibility for 10+3 Diploma holders with Mathematics) or B.Des Interior Design."
    },
    {
        "name": "Diploma in Commercial Practice / AI & Cloud Computing",
        "duration": "3 Years (6 Semesters)",
        "eligibility": "SSLC / Class 10 Pass with min 35% aggregate.",
        "subjects": "Commercial Practice: Accountancy, Shorthand/Typing, Office Automation, Business Law | Emerging Tech: Cloud, Cyber Security, AI/ML fundamentals.",
        "practical": "Tally/ERP accounting labs OR Cloud sandbox & Python ML labs (DTE Karnataka C-20/C-23).",
        "fees": "Govt/Aided: ~₹4,300–₹5,000/year | Private: ~₹20,000–₹40,000/year.",
        "jobs": "Accounts Executive, Office Administrator (Commercial Practice) OR Cloud/Data Support Associate (Emerging Tech).",
        "further_studies": "B.Com/BBA (Commercial Practice) or Lateral-entry B.E. AI/CSE via DCET (Emerging Tech)."
    }
]

ITI_TRADES = [
    {
        "name": "Electrician (NCVT Engineering Trade)",
        "duration": "2 Years",
        "eligibility": "Class 10 (SSLC) Pass with Science & Mathematics.",
        "practical": "Domestic & industrial wiring, earthing, motor rewinding, transformer testing, switchgear maintenance.",
        "apprenticeship": "1-year NAPS / Apprentices Act training at BESCOM, Railways, BHEL, KPTCL, or private plants.",
        "jobs": "Licensed Wireman/Electrician, Railway/Metro Technician, Industrial Maintenance Electrician, Self-employed contractor.",
        "further_ed": "2nd PUC Equivalency (via KSEAB language exam) + Lateral entry into 2nd-Year Polytechnic Diploma (EEE/ECE)."
    },
    {
        "name": "Fitter (NCVT Engineering Trade)",
        "duration": "2 Years",
        "eligibility": "Class 10 (SSLC) Pass with Science & Mathematics.",
        "practical": "Filing, drilling, threading, lathe basics, precision measurement (vernier/micrometer), machine assembly.",
        "apprenticeship": "High demand at HAL, BEML, Indian Railways, ISRO workshops, automotive OEMs.",
        "jobs": "Mechanical Fitter, Maintenance Technician, Assembly Line Specialist, Shipyard/PSU Technician.",
        "further_ed": "Polytechnic Diploma lateral entry (Mechanical), CITS (Craft Instructor Training Scheme) to become ITI instructor."
    },
    {
        "name": "Welder (NCVT Engineering Trade)",
        "duration": "1 Year",
        "eligibility": "Class 8 or Class 10 Pass (per DGT/state module rules).",
        "practical": "Arc welding, Gas welding, MIG/MAG, TIG welding, structural steel cutting & joint inspection.",
        "apprenticeship": "Shipbuilding, Metro rail construction, heavy fabrication, oil & gas, infrastructure firms.",
        "jobs": "Certified Industrial Welder, Structural Fabricator, Pipeline Welder (strong domestic & overseas demand).",
        "further_ed": "Advanced welding certifications (ASME/AWS), NIOS 10th/12th if needed, CITS."
    },
    {
        "name": "COPA — Computer Operator & Programming Assistant",
        "duration": "1 Year",
        "eligibility": "Class 10 (SSLC) Pass from a recognized board.",
        "practical": "PC fundamentals, MS Office/LibreOffice, Tally accounting, HTML/CSS/JavaScript, Python basics, Cybersecurity hygiene.",
        "apprenticeship": "Government offices, banks, IT helpdesks, BPOs, private SMEs via NAPS.",
        "jobs": "Data Entry & Office Assistant, Junior Web/IT Operator, Computer Lab Assistant, E-Governance Seva Kendra operator.",
        "further_ed": "NIOS/PUC for degree entry, BCA/BA/B.Com, Diploma in Computer Science."
    },
    {
        "name": "Electronics Mechanic (NCVT Engineering Trade)",
        "duration": "2 Years",
        "eligibility": "Class 10 (SSLC) Pass with Science & Mathematics.",
        "practical": "SMD soldering, PCB fault diagnosis, SMPS/UPS repair, microcontroller basics, consumer & industrial electronics.",
        "apprenticeship": "BEL, BHEL, telecom equipment makers, medical electronics & EV charger service centers.",
        "jobs": "Electronics Repair Technician, PCB Assembly Technician, Telecom/EV Hardware Service Engineer.",
        "further_ed": "2nd PUC Equivalency + Lateral entry to 2nd-Year Polytechnic Diploma (ECE/EEE), CITS."
    },
    {
        "name": "Mechanic Motor Vehicle (MMV) / Mechanic Diesel",
        "duration": "2 Years (MMV) / 1 Year (Diesel)",
        "eligibility": "Class 10 (SSLC) Pass with Science & Mathematics.",
        "practical": "Petrol/Diesel engine overhauling, fuel injection, braking, transmission, EV/hybrid basics & diagnostics.",
        "apprenticeship": "KSRTC/BMTC workshops, Toyota, Tata Motors, Mahindra, Bosch service centers.",
        "jobs": "Automotive Technician, Fleet Maintenance Mechanic, EV Service Technician, Workshop Owner.",
        "further_ed": "Polytechnic Diploma lateral entry (Automobile/Mechanical), CITS."
    },
    {
        "name": "Draughtsman (Civil / Mechanical)",
        "duration": "2 Years",
        "eligibility": "Class 10 (SSLC) Pass with Science & Mathematics.",
        "practical": "Engineering graphics, AutoCAD 2D/3D, building plan drafting (Civil) or machine part blueprints (Mechanical).",
        "apprenticeship": "Architectural studios, civil contractors, PWD, manufacturing design offices.",
        "jobs": "CAD Draughtsman, Junior Design Detailer, Surveying Assistant.",
        "further_ed": "Lateral entry into 2nd-Year Polytechnic Diploma (Civil/Mechanical)."
    },
    {
        "name": "Refrigeration & Air Conditioning (RAC)",
        "duration": "2 Years",
        "eligibility": "Class 10 (SSLC) Pass with Science & Mathematics.",
        "practical": "HVAC systems, split/central AC installation, commercial cold storage, compressor & refrigerant servicing.",
        "apprenticeship": "Blue Star, Voltas, Daikin, hospital/hotel facility management teams.",
        "jobs": "HVAC Technician, Cold-Chain Maintenance Specialist, Independent AC/Appliance Entrepreneur.",
        "further_ed": "Polytechnic lateral entry (Mechanical), CITS."
    },
    {
        "name": "Machinist / Turner & Industry 4.0 CNC Trades",
        "duration": "2 Years",
        "eligibility": "Class 10 (SSLC) Pass with Science & Mathematics.",
        "practical": "Lathe turning, milling, grinding, CNC programming & operation (upgraded in Karnataka Govt ITIs with Tata Technologies).",
        "apprenticeship": "Aerospace precision suppliers, Peenya/Bommasandra/Belagavi industrial clusters, PSUs.",
        "jobs": "CNC Operator/Programmer, Precision Machinist, Tool Room Technician.",
        "further_ed": "Polytechnic Mechanical lateral entry, KGTTI CNC/Automation certifications."
    }
]

OTHER_AFTER_10TH = [
    {
        "title": "NIOS (National Institute of Open Schooling) — Senior Secondary",
        "body": "Ministry of Education, Govt. of India (nios.ac.in)",
        "description": "Flexible 10+2 schooling with choice of 5+ subjects across Science, Commerce, and Humanities, On-Demand Exams, and Transfer of Credit.",
        "who_for": "Students needing flexible pace, sports/arts trainees, working youth, or learners switching subjects.",
        "recognition": "Fully recognized by UGC, AIU, UPSC, NTA (JEE/NEET/CUET) and state universities for higher education and government jobs."
    },
    {
        "title": "Karnataka Open Schooling (KOS) / KSEAB Open Tracks",
        "body": "Karnataka School Examination and Assessment Board (kseab.karnataka.gov.in)",
        "description": "State open schooling options helping out-of-school youth or ITI graduates earn Secondary/Senior Secondary equivalency.",
        "who_for": "Students seeking state-level equivalency or flexible completion alongside vocational training.",
        "recognition": "Valid for state higher education and government recruitment as per Karnataka norms."
    },
    {
        "title": "Skill India (PMKVY) & Karnataka CMKKY / KGTTI",
        "body": "NSDC / Skill India Digital (skillindiadigital.gov.in) & KGTTI (kgtti.com)",
        "description": "Short-term (3–12 month) industry-certified NSQF courses in CNC, Mechatronics, Cloud, Solar PV, Healthcare, Beauty & Wellness, and Hospitality.",
        "who_for": "Youth wanting rapid, subsidized practical job readiness.",
        "recognition": "NSDC / Sector Skill Council certificates recognized by industry employers."
    },
    {
        "title": "National Apprenticeship Promotion Scheme (NAPS)",
        "body": "Ministry of Skill Development & Entrepreneurship (apprenticeshipindia.gov.in)",
        "description": "Earn-while-you-learn structured on-the-job training in factories, PSUs, IT firms, and service enterprises with monthly stipend.",
        "who_for": "Class 10/12 passouts, ITI holders, and Diploma graduates seeking real industry experience.",
        "recognition": "National Apprenticeship Certificate (NAC) boosts PSU and government technician recruitment."
    },
    {
        "title": "Recognised Professional Certificate Programmes",
        "body": "NIELIT (nielit.gov.in), ICAI/Skill Portals, SWAYAM/NPTEL",
        "description": "Foundational credentials like NIELIT CCC (Course on Computer Concepts), Tally Prime GST Accounting, Digital Marketing, or CAD Drafting.",
        "who_for": "Students adding practical digital or accounting skills alongside PUC, Diploma, or Open Schooling.",
        "recognition": "NIELIT CCC is widely accepted in government clerical recruitment; SWAYAM courses carry UGC academic credit framework support."
    }
]

DIPLOMA_ITI_PROGRESSIONS = {
    "diploma": [
        {
            "title": "1. Lateral-Entry B.E. / B.Tech (via KEA DCET)",
            "badge": "Most Popular",
            "details": "Enter directly into the 2nd Year (3rd Semester) of B.E./B.Tech in Karnataka engineering colleges (10% reserved seats + unfilled seats). Takes 3 years instead of 4. Eligibility: Min 45% aggregate in Diploma (40% for SC/ST/OBC Karnataka)."
        },
        {
            "title": "2. PSU, Government & Core Industry Jobs",
            "badge": "Immediate Career",
            "details": "Apply for Junior Engineer (JE) posts in SSC JE, Indian Railways (RRB JE), KPTCL/BESCOM, PWD, ISRO Technical Assistant, DRDO CEPTAM, HAL, BEL, and private manufacturing/IT companies."
        },
        {
            "title": "3. Paid Apprenticeships (NATS / BOAT)",
            "badge": "Earn & Learn",
            "details": "1-year Diploma Apprenticeship under the Board of Apprenticeship Training (BOAT South Region) at PSUs and top MNCs with monthly stipends."
        },
        {
            "title": "4. Advanced Post-Diploma & KGTTI Specialisations",
            "badge": "Upskilling",
            "details": "1-year Post-Diploma in Tool Design (GTTC / NTTF), Industrial Automation, PLC/SCADA, EV Powertrains, or CISCO/AWS certifications."
        },
        {
            "title": "5. B.Arch / B.Sc / Management & Entrepreneurship",
            "badge": "Alternate Paths",
            "details": "10+3 Diploma holders with Mathematics can take NATA for B.Arch, or pursue BBA/B.Com/AMIE, or launch MSME workshops using PMEGP/Mudra loans."
        }
    ],
    "iti": [
        {
            "title": "1. National Apprenticeship (NAPS / NAC)",
            "badge": "Essential Step",
            "details": "Register on apprenticeshipindia.gov.in for 1-year paid training in Railways, HAL, BHEL, KSRTC, or private plants to earn the National Apprenticeship Certificate (NAC) — mandatory for many PSU technician jobs."
        },
        {
            "title": "2. Lateral Entry to Polytechnic Diploma (2nd Year)",
            "badge": "Academic Upgrade",
            "details": "2-year NCVT ITI graduates are eligible for lateral entry into the 2nd year (3rd semester) of corresponding Polytechnic Diploma branches through DTE Karnataka counselling."
        },
        {
            "title": "3. II PUC / Class 12 Equivalency (KSEAB)",
            "badge": "Degree Bridge",
            "details": "In Karnataka, 2-year ITI graduates can clear designated language papers through KSEAB/NIOS to obtain Class 12 equivalency, unlocking BA, B.Com, BBA, or BCA degrees."
        },
        {
            "title": "4. CITS (Craft Instructor Training Scheme)",
            "badge": "Teaching Path",
            "details": "1-year DGT instructor training at NSTIs (including NSTI Bengaluru) qualifying graduates to become Vocational Instructors in Government and Private ITIs."
        },
        {
            "title": "5. Government Technician Recruitment & Self-Employment",
            "badge": "Employment & Business",
            "details": "Apply for RRB ALP/Technician, MES, KPTCL Lineman/Station Attendant, Navy Tradesman, or get a Wireman/Contractor licence to start an electrical, HVAC, welding, or auto service business."
        }
    ]
}

AFTER_GRAD_PATHS = [
    {
        "title": "M.Tech / M.E. (Master of Technology / Engineering)",
        "duration": "2 Years",
        "eligibility": "B.E./B.Tech or M.Sc. (relevant discipline) with valid GATE or Karnataka PGCET score.",
        "admission": "COAP / CCMT counselling via GATE (with ₹12,400/month AICTE stipend for GATE qualifiers) or KEA PGCET for Karnataka state colleges.",
        "fees": "Govt/IIT/NIT: ₹30,000–₹1.5L/year | Private Karnataka (PGCET): ~₹65,000–₹1.2L/year.",
        "careers": "R&D Engineer, VLSI/Structural/AI Specialist, PSU Engineer, Assistant Professor, PhD path."
    },
    {
        "title": "MBA / PGDM (Master of Business Administration)",
        "duration": "2 Years",
        "eligibility": "Any recognized Bachelor's degree with min 50% marks (45% for reserved categories).",
        "admission": "CAT (IIMs/top B-schools), XAT, SNAP, MAT, CMAT, or Karnataka PGCET / KMAT.",
        "fees": "Govt/University MBA (PGCET): ₹50,000–₹1.2L total | IIMs/Top Private: ₹12L–₹26L total.",
        "careers": "Product Manager, Management Consultant, Investment Banker, Marketing/HR/Operations Lead."
    },
    {
        "title": "M.Sc. (Master of Science)",
        "duration": "2 Years",
        "eligibility": "B.Sc. in relevant science/allied subject with 50% aggregate.",
        "admission": "IIT JAM, CUET-PG, or Karnataka university entrance/merit admissions.",
        "fees": "Govt Universities: ₹10,000–₹40,000/year | Private: ₹50,000–₹1.5L/year.",
        "careers": "Research Scientist, Data Analyst, Biopharma Specialist, Lecturer (with CSIR/UGC-NET), Lab Head."
    },
    {
        "title": "MCA (Master of Computer Applications)",
        "duration": "2 Years",
        "eligibility": "BCA / B.Sc. CS / B.Tech or any graduation with Mathematics at 10+2 or graduation level (bridge course where applicable).",
        "admission": "NIMCET (NITs), CUET-PG, or Karnataka PGCET / KMAT.",
        "fees": "Govt/PGCET seats: ₹50,000–₹90,000/year | Private: ₹1L–₹2.5L/year.",
        "careers": "Full-Stack Software Engineer, Cloud Architect, System Analyst, Cybersecurity Specialist."
    },
    {
        "title": "M.A. / M.Com / LLM (Master of Arts / Commerce / Law)",
        "duration": "M.A./M.Com: 2 Years | LLM: 1–2 Years",
        "eligibility": "M.A./M.Com: Relevant Bachelor's degree | LLM: LLB (3-year or 5-year integrated) with 50–55%.",
        "admission": "CUET-PG, CLAT PG (for NLUs/LLM), or State University merit/entrance.",
        "fees": "State Universities: ₹8,000–₹35,000/year | NLUs (LLM): ₹1.5L–₹3L/year.",
        "careers": "Corporate Counsel, Judicial Services (Civil Judge), Economist, Policy Researcher, Tax Consultant, Professor."
    },
    {
        "title": "Professional Qualifications (CA Final, CFA, CS, CPA, ACCA)",
        "duration": "1.5–4 Years",
        "eligibility": "Graduate / Intermediate qualifiers depending on body (ICAI, ICSI, CFA Institute).",
        "admission": "Direct registration with ICAI/ICSI/ICMAI (Direct Entry Route after B.Com/Grad with 55–60%) or CFA Level I–III.",
        "fees": "CA/CS/CMA: ₹50,000–₹1.2L total | CFA/ACCA: ₹1.5L–₹3.5L total.",
        "careers": "Statutory Auditor, Chief Financial Officer (CFO), Equity Research Analyst, Company Secretary."
    },
    {
        "title": "Research & Ph.D. (Doctor of Philosophy)",
        "duration": "3–6 Years",
        "eligibility": "Master's degree (55%+) or 4-year Honours Bachelor's (75%+) as per UGC Ph.D. Regulations.",
        "admission": "UGC-NET / CSIR-NET / GATE / JRF (Junior Research Fellowship ~₹37,000–₹42,000/month) + University interview.",
        "fees": "Public Universities/IISc/IITs: ₹15,000–₹60,000/year (often covered by fellowship).",
        "careers": "University Professor, Principal R&D Scientist, Think-Tank Fellow, Deep-Tech Founder."
    },
    {
        "title": "Government Competitive Examinations (UPSC, KPSC, Banking, SSC)",
        "duration": "1–2 Years dedicated prep",
        "eligibility": "Any recognized Bachelor's degree (age 21–32 for UPSC CSE; relaxations apply).",
        "admission": "UPSC CSE (IAS/IPS/IFS), KPSC KAS (Karnataka Administrative Service), SSC CGL, IBPS PO/SBI PO, RBI Grade B.",
        "fees": "Nominal exam fee (₹100–₹1,000); free coaching schemes via Karnataka Social Welfare / Dr. Ambedkar / Backward Classes portals.",
        "careers": "IAS, IPS, IFS, KAS Officer, Assistant Commissioner, Probationary Bank Officer, Income Tax Inspector."
    },
    {
        "title": "International Education & Industry Certifications",
        "duration": "MS/MBA Abroad: 1–2 Years | Certs: 2–6 Months",
        "eligibility": "Bachelor's degree + GRE/GMAT + IELTS/TOEFL/PTE for abroad; open entry for AWS, Google Cloud, Cisco CCNA, Six Sigma.",
        "admission": "University applications (Fall/Spring) + National Overseas / DAAD / Chevening / Fulbright / Erasmus scholarships.",
        "fees": "Abroad: ₹15L–₹45L/year (scholarships & assistantships reduce cost) | Industry Certs: ₹5,000–₹35,000.",
        "careers": "Global Software/Data Engineer, Research Fellow, Certified Cloud/Security Architect, Operations Black Belt."
    }
]

ROADMAPS = [
    {
        "id": "diploma-eng",
        "title": "Polytechnic Diploma → Lateral Entry Engineering → Job",
        "tag": "Practical Engineering Route (6 Years Total)",
        "steps": [
            {"stage": "10th / SSLC", "detail": "Pass SSLC with Min 35% (Science & Maths marks used for DTE merit)."},
            {"stage": "3-Yr Polytechnic Diploma", "detail": "Study CSE/Mech/Civil/ECE/EEE at Govt or Private Polytechnic (~₹4.5k/yr Govt)."},
            {"stage": "KEA DCET Exam", "detail": "Appear for Diploma Common Entrance Test (45% min; 40% SC/ST/OBC)."},
            {"stage": "3-Yr Lateral B.E./B.Tech", "detail": "Direct entry to 2nd Year Engineering (10% reserved seats across Karnataka)."},
            {"stage": "Core Tech Career / PSU", "detail": "Software Engineer, Design Engineer, PSU/Govt JE, or M.Tech via GATE."}
        ]
    },
    {
        "id": "puc-eng",
        "title": "PUC Science (PCMC/PCMB) → B.E./B.Tech → Specialisation → Job",
        "tag": "Classic Engineering Route",
        "steps": [
            {"stage": "10th / SSLC", "detail": "Strong Science & Mathematics foundation."},
            {"stage": "2-Yr PUC Science", "detail": "Choose PCMC / PCME / PCMB under Karnataka PUE / CBSE / NIOS."},
            {"stage": "KCET / COMEDK / JEE", "detail": "Crack state or national engineering entrance tests."},
            {"stage": "4-Yr B.E. / B.Tech", "detail": "Build core domain + internships + projects at VTU/NITK/Autonomous college."},
            {"stage": "Specialisation (M.Tech/MBA/Certs)", "detail": "Optional GATE M.Tech, CAT MBA, or Cloud/AI certifications."},
            {"stage": "Engineering Career", "detail": "Software, Aerospace, Electronics, Civil Infra, or R&D roles."}
        ]
    },
    {
        "id": "puc-medical",
        "title": "PUC Science (PCMB) → NEET UG → MBBS / Allied Health → Practice",
        "tag": "Medical & Healthcare Route",
        "steps": [
            {"stage": "10th / SSLC", "detail": "Focus on Biology, Chemistry, Physics basics."},
            {"stage": "2-Yr PUC (PCMB)", "detail": "Master NCERT Physics, Chemistry & Biology (50% PCB min; 40% SC/ST/OBC)."},
            {"stage": "NEET UG Exam", "detail": "720-mark NTA exam; KEA counselling for Karnataka Govt & Private seats."},
            {"stage": "5.5-Yr MBBS (incl. 1-Yr Internship)", "detail": "Or BDS (5 yrs), BAMS/BHMS (5.5 yrs), B.Sc. Nursing / Allied Health (4 yrs)."},
            {"stage": "NEET PG / Clinical Practice", "detail": "MD/MS Specialization or Medical Officer / Hospital practice."}
        ]
    },
    {
        "id": "puc-commerce",
        "title": "PUC Commerce (CEBA/SEBA/BEBA) → B.Com / CA → Finance Leader",
        "tag": "Finance, Accounting & Management Route",
        "steps": [
            {"stage": "10th / SSLC", "detail": "Build comfort with arithmetic and logic."},
            {"stage": "2-Yr PUC Commerce", "detail": "Choose CEBA, SEBA, BEBA, or HEBA."},
            {"stage": "CA Foundation / CUET / IPMAT", "detail": "Register with ICAI for CA, or target top B.Com/BBA/Economics colleges."},
            {"stage": "3–4 Yr B.Com / BBA + CA Inter", "detail": "Complete 2–3 years Articleship training alongside CA Intermediate."},
            {"stage": "CA Final / MBA / CFA", "detail": "Qualify as Chartered Accountant, CS, CMA, or MBA Finance."},
            {"stage": "Corporate / Advisory Career", "detail": "Auditor, CFO Track, Investment Banker, Tax Advisor, Entrepreneur."}
        ]
    },
    {
        "id": "puc-arts",
        "title": "PUC Arts (HEPS/HEPG) → CLAT / BA → Law, Media or Civil Services",
        "tag": "Law, Policy & Humanities Route",
        "steps": [
            {"stage": "10th / SSLC", "detail": "Develop reading, writing, and current affairs habits."},
            {"stage": "2-Yr PUC Arts", "detail": "Choose HEPS, HEPG, or Psychology combination."},
            {"stage": "CLAT / CUET / NID-DAT", "detail": "Target NLUs (like NLSIU Bengaluru), Central Universities, or Design institutes."},
            {"stage": "3–5 Yr BA LLB / BA (Hons) / B.Des", "detail": "Moot courts, policy internships, media production, or design studios."},
            {"stage": "UPSC / KPSC / LLM / Practice", "detail": "Prepare for Civil Services, Judicial exams, or specialized Master's."},
            {"stage": "Leadership Career", "detail": "Advocate, IAS/KAS Officer, Journalist, Psychologist, UX Designer."}
        ]
    },
    {
        "id": "iti-skill",
        "title": "10th → ITI Trade → NAPS Apprenticeship → Technician / Diploma / Business",
        "tag": "Fast-Track Skilled Trade & Industry Route",
        "steps": [
            {"stage": "8th / 10th SSLC", "detail": "Pass Class 10 (Class 8 accepted for select trades like Welder)."},
            {"stage": "1–2 Yr NCVT ITI Trade", "detail": "Hands-on training in Electrician, Fitter, COPA, EV Mechanic, or CNC."},
            {"stage": "NAPS Apprenticeship (1 Yr)", "detail": "Paid industry training to earn National Apprenticeship Certificate (NAC)."},
            {"stage": "Dual Upgrade Option", "detail": "2nd-Year Polytechnic Diploma lateral entry OR KSEAB 2nd PUC Equivalency."},
            {"stage": "Skilled Career / Enterprise", "detail": "PSU/Railway Technician, Overseas Skilled Trade, or Licensed Contractor."}
        ]
    }
]

FAQS = [
    {
        "q": "What is the best option right after 10th (SSLC) in Karnataka?",
        "a": "There is no single 'best' option for everyone. Choose PUC (Science/Commerce/Arts) if you want university degrees or competitive exams like JEE, NEET, CLAT, or CA. Choose a 3-year Polytechnic Diploma if you prefer hands-on engineering with the option to enter 2nd-year B.E. via DCET later. Choose ITI if you want rapid practical job readiness in 1–2 years."
    },
    {
        "q": "Can a Diploma student become a full B.E. / B.Tech Engineer without doing 11th and 12th?",
        "a": "Yes! Under DTE Karnataka and KEA rules, students who complete a 3-year Polytechnic Diploma (min 45% general / 40% reserved) can write the DCET exam and join directly into the 2nd Year (3rd Semester) of B.E./B.Tech — taking 3 years after Diploma."
    },
    {
        "q": "Can ITI students pursue a Polytechnic Diploma or a Degree later?",
        "a": "Yes. Graduates of 2-year NCVT ITI trades are eligible for lateral entry into the 2nd year of Polytechnic Diploma in Karnataka, and can also earn 2nd PUC equivalency via KSEAB language exams to enter degree courses."
    },
    {
        "q": "If I take Commerce or Arts in PUC, can I still study Law or Management?",
        "a": "Absolutely. Both Commerce and Arts students are 100% eligible for 5-year Integrated Law (BA LLB / BBA LLB via CLAT), BBA, B.Com, BHM (Hotel Management), Design (B.Des), Journalism, and UPSC/KPSC Civil Services."
    },
    {
        "q": "Are scholarships available for low-income students in Karnataka?",
        "a": "Yes. The Karnataka State Scholarship Portal (SSP — ssp.karnataka.gov.in) offers Post-Matric Scholarships, Vidyasiri food/accommodation support, and fee reimbursements for SC/ST/OBC/Minority/EWS students. Additionally, the KCET SNQ (Supernumerary Quota) offers major tuition waivers for families below the official income limit."
    },
    {
        "q": "Is NIOS valid for JEE, NEET, UPSC, and Karnataka government admissions?",
        "a": "Yes. NIOS (National Institute of Open Schooling) is an autonomous board under the Ministry of Education, Government of India, and its Class 10 and Class 12 certificates are recognized for JEE Main, NEET UG, CUET, UPSC, and university admissions provided subject and percentage criteria are met."
    }
]
