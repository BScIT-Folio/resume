"""The resume itself. Edit the text here.

The matching Word version is assets/resume.docx; keep the two in step.
"""
from resume.models import (Certification, ContactPoint, Job, Link, Person, Project, Resume,
                           School, Topic)

PERSON = Person(
    title="Mr",
    first_names="Karabo Nhlamulo",
    last_name="Magongwa",
    role="PHP Developer",
    qualification="BScIT in Software Engineering",
)

# (icon, screen-reader label, text, link or None)
CONTACT = [
    ContactPoint("mail", "Email", "magongwa.nk@gmail.com", "mailto:magongwa.nk@gmail.com"),
    ContactPoint("chat", "WhatsApp", "+27 82 435 5859", "https://wa.me/27824355859"),
    ContactPoint("phone", "Phone", "+27 67 252 1424", "tel:+27672521424"),
    ContactPoint("pin", "Location", "South Africa (Remote / Hybrid)", None),
]

# Resume is this page on GitHub Pages.
QUICK_LINKS = [
    Link("Resume", "https://bscit-folio.github.io/resume/"),
    Link("Portfolio", "https://portfolio-ashen-three-67.vercel.app/"),
    Link("Projects", "https://projects-nine-brown.vercel.app/"),
]

SUMMARY = (
    "PHP Developer with 7+ years of experience building and supporting web applications "
    "for business operations. I specialise in PHP, Laravel, REST APIs and database "
    "performance. My background in network infrastructure informs how I design, deploy "
    "and troubleshoot production systems."
)

CORE_SKILLS = [
    Topic("Systems Analysis & Architecture",
          "Identifying problems and designing solutions through business requirements analysis, "
          "systems evaluation, architectural design, scalability assessment and technical "
          "problem-solving."),
    Topic("Software Engineering & Integration",
          "Full-stack development, API integration, AI agent "
          "orchestration, context engineering and software development lifecycle (SDLC) "
          "automation."),
    Topic("Systems Design, Delivery & Operational Support",
          "Solution delivery across cloud deployment, containerisation, CI/CD automation, "
          "production monitoring, root cause analysis and operational continuity."),
]

TECHNOLOGIES = [
    Topic("Programming Languages", "PHP, JavaScript (ES6+), TypeScript, C#, Java, Python, T-SQL"),
    Topic("Frameworks & Runtimes", "Laravel, React, Node.js, .NET, Spring Boot"),
    Topic("CMS & E-commerce", "WordPress, WooCommerce"),
    Topic("Databases & Data Services",
          "MySQL, PostgreSQL, Microsoft SQL Server, Redis, Supabase"),
    Topic("Infrastructure & DevOps", "Docker, Linux, WSL, AWS, Azure DevOps, Jenkins, CI/CD"),
    Topic("Development Tools", "Git, GitHub, Vercel, Claude, OpenAI API"),
]

EXPERIENCE = [
    Job(
        role="Independent Software Developer",
        company="SaaS & Digital Solutions - Remote",
        dates="December 2024 – Present",
        intro="",
        duties=[
            "Build PHP and Laravel applications that connect business systems through REST APIs.",
            "Develop responsive WordPress websites, corporate portfolios and landing pages.",
            "Configure WooCommerce stores for payments, inventory control and order processing.",
            "Automate customer enquiries and service requests through third-party integrations.",
        ],
        stack=Topic("Technology Stack", "PHP, Laravel, WordPress, WooCommerce, React, MySQL, "
                                        "Docker, GitHub, Vercel"),
    ),
    Job(
        role="Software Developer (Hybrid)",
        company="Sonxit Pty Ltd - Randburg",
        dates="February 2020 – November 2024",
        intro="Worked as a full-stack developer contributing to logistics and service-based "
              "web applications used daily by operational teams. Focused on scalable "
              "architecture, reliable deployments, and maintainable code.",
        duties=[
            "Built modular Laravel services and reusable React components for web applications "
            "used daily by logistics and service teams.",
            "Designed REST APIs to exchange data with third-party systems and support "
            "operational workflows.",
            "Optimised MySQL queries and backend logic to improve application response times.",
            "Automated builds and deployments with Docker and CI/CD pipelines, collaborating "
            "with remote teams to review code and release updates.",
        ],
        stack=Topic("Technology Stack", "React, Laravel, PHP, JavaScript, TypeScript, MySQL, "
                                        "Docker, Git, Linux, REST APIs"),
    ),
    Job(
        role="Software Systems Developer (Full-time)",
        company="MDS Collivery - Johannesburg",
        dates="January 2018 – July 2019",
        intro="Supported the development and optimisation of logistics systems handling high "
              "transaction volumes. Focused on backend reliability, real-time processing, "
              "and system stability.",
        duties=[
            "Developed PHP backend services for high-volume logistics transactions and "
            "real-time data processing.",
            "Optimised SQL queries to improve the performance of operational reports.",
            "Implemented testing and deployment workflows using Docker and Jenkins.",
            "Monitored production systems and investigated application faults to maintain "
            "service availability.",
        ],
        stack=Topic("Technology Stack", "PHP, Laravel, SQL/MySQL, Linux, Docker, Jenkins, "
                                        "CI/CD, Git"),
    ),
    Job(
        role="Junior Networking Technician (Full-time)",
        company="PMD MS Telecommunications - Centurion",
        dates="January 2016 – December 2017",
        intro="Provided infrastructure and network support for enterprise environments. "
              "Developed foundational knowledge of hardware, networks, and system "
              "reliability.",
        duties=[
            "Installed and configured local and wide area networks for enterprise clients.",
            "Diagnosed network, hardware and operating system faults to restore connectivity.",
            "Provided on-site and remote technical support for daily business operations.",
            "Maintained network documentation and compliance records.",
        ],
        stack=Topic("Tools", "TCP/IP, Linux, network configuration, hardware installation, "
                             "system support"),
    ),
]

EDUCATION = [
    School(
        name="Belgium Campus ITversity",
        award="Bachelor of Science in Information Technology",
        dates="2020 – 2024",
        projects=[
            Project(
                name="The Programmer’s Odyssey - Student Management System",
                text="Developed a centralised student management platform integrating secure "
                     "authentication, registration workflows and administrative dashboards.",
                links=[
                    Link("Organisation", "https://github.com/Programmers-Odyssey"),
                    Link("Project Link",
                         "https://github.com/orgs/Programmers-Odyssey/repositories"),
                ],
                stack=Topic("Technology Stack", "Java, Spring Boot, MySQL"),
            ),
            Project(
                name="The Developer’s Odyssey - Task Management System",
                text="Developed a mobile web application supporting task management, defect "
                     "tracking and development workflow visibility.",
                links=[
                    Link("Organisation", "https://github.com/Developers-Odyssey"),
                    Link("Project Link",
                         "https://github.com/Developers-Odyssey/project_task_app"),
                ],
                stack=Topic("Technology Stack", "JavaScript, HTML5, CSS"),
            ),
        ],
    ),
    School(
        name="Belgium Campus ITversity",
        award="Diploma in Software Development",
        dates="2013 – 2016",
        projects=[
            Project(
                name="Virtual Shop - Virtual Reality Commerce",
                text="Collaborated on the design of an immersive retail concept integrating "
                     "virtual reality and 3D merchandise visualisation.",
                links=[
                    Link("Collaboration",
                         "https://www.linkedin.com/in/karabo-devfolio"),
                ],
                stack=Topic("Associated Technologies", "C#, Unity, Blender, WebGL"),
            ),
        ],
    ),
    School(
        name="Willowridge High School",
        award="National Senior Certificate",
        dates="2008 – 2012",
        projects=[],
    ),
]

CERTIFICATIONS = [
    Certification("LinkedIn Learning", [
        "Full-Stack Web Development",
        "Programming Foundations",
        "Database Foundations",
        "Frontend Development Fundamentals",
    ]),
    Certification("Microsoft", [
        "Database Applications",
        "Spreadsheet Fundamentals",
        "Presentation Applications",
        "Computer Fundamentals",
    ]),
]

PROFESSIONAL_DEVELOPMENT = [
    Topic("Website Development",
          "Custom WordPress websites, corporate portfolios and responsive landing pages."),
    Topic("E-commerce Development",
          "WooCommerce stores, payment integrations and inventory management."),
    Topic("Custom Software Development",
          "PHP and Laravel applications, SaaS platforms and REST API integrations."),
    Topic("AI and Business Automation",
          "AI agent orchestration, automated workflows and third-party system integrations."),
]

_SONXIT_LISTING = ("https://www.fnbdirectory.co.za/"
                   "sonxit-marketing-agencies-in-noordwyk-midrand-gauteng-107079.html")

CASE_STUDIES = [
    Project(
        name="Sonxit Pty Ltd - Digital Agency Platform",
        text="Shipment tracking, automated quotations and courier API integration through a "
             "custom logistics management platform.",
        links=[
            Link("Brand Portfolio", _SONXIT_LISTING),
            Link("Company Portfolio", _SONXIT_LISTING),
            Link("Website Link", "https://sonxit.co.za/"),
        ],
        stack=Topic("Technology Stack", "PHP, WordPress, MySQL, REST APIs"),
    ),
    Project(
        name="Walk Run Cycle - Community Health Engagement Platform",
        text="WordPress platform for finding walking, running and cycling routes across UK "
             "cities, with a companion mobile app.",
        links=[
            Link("Feature Showcase", "https://walkruncycle.com/"),
            Link("Website Link", "https://walkruncycle.com/"),
        ],
        stack=Topic("Technology Stack", "PHP, WordPress, MySQL, Redis"),
    ),
    Project(
        name="INETAXIS - Digital Marketing Agency Platform",
        text="Collaborated as a backend support specialist on an intelligent customer "
             "support platform with ticket classification, knowledge retrieval and automated "
             "service workflows for clients in Johannesburg.",
        links=[
            Link("E-commerce Solutions", "https://www.inetaxis.co.za/ecommerce/"),
            Link("Website Link", "https://www.inetaxis.co.za/"),
        ],
        stack=Topic("Technology Stack", "PHP, WordPress, OpenAI API, MySQL"),
    ),
]

RESUME = Resume(
    person=PERSON,
    contact=CONTACT,
    quick_links=QUICK_LINKS,
    summary=SUMMARY,
    core_skills=CORE_SKILLS,
    technologies=TECHNOLOGIES,
    experience=EXPERIENCE,
    education=EDUCATION,
    certifications=CERTIFICATIONS,
    professional_development=PROFESSIONAL_DEVELOPMENT,
    case_studies=CASE_STUDIES,
    references="Available upon request",
)
