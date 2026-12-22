"""All resume content. Edit this file, then run build.py.

The matching Word version is assets/resume.docx; keep the two in step.
"""

FIRST_NAMES = "Karabo Nhlamulo"
LAST_NAME = "Magongwa"
TITLE_PREFIX = "Mr"
QUALIFICATION = "BScIT in Software Engineering"
ROLE = "PHP Developer"
DOCUMENT_TYPE = "Curriculum Vitae"

# (icon, screen-reader label, text, link or None)
CONTACT = [
    ("mail", "Email", "magongwa.nk@gmail.com", "mailto:magongwa.nk@gmail.com"),
    ("chat", "WhatsApp", "+27 82 435 5859", "https://wa.me/27824355859"),
    ("phone", "Phone", "+27 67 252 1424", "tel:+27672521424"),
    ("pin", "Location", "South Africa (Remote / Hybrid)", None),
]

# Resume is this page on GitHub Pages.
QUICK_LINKS = [
    ("Resume", "https://bscit-folio.github.io/resume/"),
    ("Portfolio", "https://portfolio-ashen-three-67.vercel.app/"),
    ("Projects", "https://projects-nine-brown.vercel.app/"),
]

SUMMARY = (
    "PHP Developer with 7+ years of experience building and supporting web applications "
    "for business operations. I specialise in Python, Laravel, REST APIs and database "
    "performance. My background in network infrastructure informs how I design, deploy "
    "and troubleshoot production systems."
)

CORE_SKILLS = [
    ("Systems Analysis & Architecture",
     "Problem identification by applying design for business requirements analysis, systems "
     "evaluation, architectural design, scalability assessment and technical problem-solving."),
    ("Software Engineering & Integration",
     "Systems development operations for full-stack development, API integration, AI agent "
     "orchestration, context engineering and software development lifecycle (SDLC) automation."),
    ("Systems Design, Delivery & Operational Support",
     "Solution delivery for cloud deployment, containerisation, CI/CD automation, production "
     "monitoring, root cause analysis and operational continuity."),
]

TECHNOLOGIES = [
    ("Programming Languages", "PHP, JavaScript (ES6+), TypeScript, C#, Java, Python, T-SQL"),
    ("Frameworks & Runtimes", "Laravel, React, Node.js, .NET, Spring Boot"),
    ("CMS & E-commerce", "WordPress, WooCommerce"),
    ("Databases & Data Services",
     "MySQL, PostgreSQL, Microsoft SQL Server, Redis, Supabase"),
    ("Infrastructure & DevOps", "Docker, Linux, WSL, AWS, Azure DevOps, Jenkins, CI/CD"),
    ("Development Tools", "Git, GitHub, Vercel, Claude, OpenAI API"),
]

EXPERIENCE = [
    {
        "role": "Independent Software Developer",
        "company": "SaaS & Digital Solutions - Remote",
        "dates": "December 2024 – Present",
        "intro": "",
        "duties": [
            "Build PHP and Laravel applications that connect business systems through REST APIs.",
            "Develop responsive WordPress websites, corporate portfolios and landing pages.",
            "Configure WooCommerce stores for payments, inventory control and order processing.",
            "Automate customer enquiries and service requests through third-party integrations.",
        ],
        "stack": ("Technology Stack", "PHP, Laravel, WordPress, WooCommerce, React, MySQL, "
                  "Docker, GitHub, Vercel"),
    },
    {
        "role": "Software Developer (Hybrid)",
        "company": "Sonxit Pty Ltd - Randburg",
        "dates": "February 2020 – November 2024",
        "intro": "Worked as a full-stack developer contributing to logistics and service-based "
                 "web applications used daily by operational teams. Focused on scalable "
                 "architecture, reliable deployments, and maintainable code.",
        "duties": [
            "Built modular Laravel services and reusable React components for web applications "
            "used daily by logistics and service teams.",
            "Designed REST APIs to exchange data with third-party systems and support "
            "operational workflows.",
            "Optimised MySQL queries and backend logic to improve application response times.",
            "Automated builds and deployments with Docker and CI/CD pipelines, collaborating "
            "with remote teams to review code and release updates.",
        ],
        "stack": ("Tech stack", "React, Laravel, PHP, JavaScript, TypeScript, MySQL, Docker, "
                  "Git, Linux, REST APIs"),
    },
    {
        "role": "Software Systems Developer (Full-time)",
        "company": "MDS Collivery - Johannesburg",
        "dates": "January 2018 – July 2019",
        "intro": "Supported the development and optimization of logistics systems handling high "
                 "transaction volumes. Focused on backend reliability, real-time processing, "
                 "and system stability.",
        "duties": [
            "Developed PHP backend services for high-volume logistics transactions and "
            "real-time data processing.",
            "Optimised SQL queries to improve the performance of operational reports.",
            "Implemented testing and deployment workflows using Docker and Jenkins",
            "Monitored production systems and investigated application faults to maintain "
            "service availability.",
        ],
        "stack": ("Tech stack", "PHP, Laravel, SQL/MySQL, Linux, Docker, Jenkins, CI/CD, Git"),
    },
    {
        "role": "Junior Networking Technician (Full-time)",
        "company": "PMD MS Telecommunications - Centurion",
        "dates": "January 2016 – December 2017",
        "intro": "Provided infrastructure and network support for enterprise environments. "
                 "Developed foundational knowledge of hardware, networks, and system "
                 "reliability.",
        "duties": [
            "Installed and configured local and wide area networks for enterprise clients.",
            "Diagnosed network, hardware and operating system faults to restore connectivity.",
            "Provided on-site and remote technical support for daily business operations.",
            "Maintained network documentation and compliance records.",
        ],
        "stack": ("Tools", "TCP/IP, Linux, network configuration, hardware installation, "
                  "system support"),
    },
]

EDUCATION = [
    {
        "school": "Belgium Campus ITversity",
        "award": "Bachelor of Science in Information Technology",
        "dates": "2020 – 2024",
        "projects": [
            {
                "name": "The Programmer’s Odyssey - Student Management System",
                "text": "Developed a centralised student management platform integrating secure "
                        "authentication, registration workflows and administrative dashboards.",
                "links": [
                    ("Organization", "https://github.com/Programmers-Odyssey"),
                    ("Project Link",
                     "https://github.com/orgs/Programmers-Odyssey/repositories"),
                ],
                "stack": ("Technology Stack", "Java, Spring Boot, MySQL"),
            },
            {
                "name": "The Developer’s Odyssey - Task Management System",
                "text": "Developed a mobile web application supporting task management, defect "
                        "tracking and development workflow visibility.",
                "links": [
                    ("Organization", "https://github.com/Developers-Odyssey"),
                    ("Project Link",
                     "https://github.com/Developers-Odyssey/project_task_app"),
                ],
                "stack": ("Technology Stack", "JavaScript, HTML5, CSS"),
            },
        ],
    },
    {
        "school": "Diploma in Software Development",
        "award": "",
        "dates": "2013 – 2016",
        "projects": [
            {
                "name": "Virtual Shop - Virtual Reality Commerce",
                "text": "Collaborated on the design of an immersive retail concept integrating "
                        "virtual reality and 3D merchandise visualisation.",
                "links": [
                    ("Collaboration",
                     "https://www.linkedin.com/in/karabo-devfolio"),
                ],
                "stack": ("Associated Technologies", "C#, Unity, Blender, WebGL"),
            },
        ],
    },
    {
        "school": "Willowridge High School",
        "award": "National Senior Certificate",
        "dates": "2008 – 2012",
        "projects": [],
    },
]

CERTIFICATIONS = [
    ("LinkedIn Learning", [
        "Full-Stack Web Development",
        "Programming Foundations",
        "Database Foundations",
        "Frontend Development Fundamentals",
    ]),
    ("Microsoft", [
        "Database Applications",
        "Spreadsheet Fundamentals",
        "Presentation Applications",
        "Computer Fundamentals",
    ]),
]

PROFESSIONAL_DEVELOPMENT = [
    ("Website Development",
     "Custom WordPress websites, corporate portfolios and responsive landing pages."),
    ("E-commerce Development",
     "WooCommerce stores, payment integrations and inventory management."),
    ("Custom Software Development",
     "PHP and Laravel applications, SaaS platforms and REST API integrations."),
    ("AI and Business Automation",
     "AI agent orchestration, automated workflows and third-party system integrations."),
]

_SONXIT_LISTING = ("https://www.fnbdirectory.co.za/"
                   "sonxit-marketing-agencies-in-noordwyk-midrand-gauteng-107079.html")

CASE_STUDIES = [
    {
        "name": "Sonxit Pty Ltd - Digital Agency Platform",
        "text": "Shipment tracking, automated quotations and courier API integration through a "
                "custom logistics management platform.",
        "links": [
            ("Brand Portfolio", _SONXIT_LISTING),
            ("Company Portfolio", _SONXIT_LISTING),
            ("Website Link", "https://sonxit.co.za/"),
        ],
        "stack": ("Technology Stack", "PHP, WordPress, MySQL, REST APIs"),
    },
    {
        "name": "Walk Run Cycle - Community Health Engagement Platform",
        "text": "Integrated online retail solution supporting inventory management, payment "
                "processing and order fulfilment automation.",
        "links": [
            ("Feature Showcase", "https://walkruncycle.com/"),
            ("Website Link", "https://walkruncycle.com/"),
        ],
        "stack": ("Technology Stack", "PHP, WordPress, MySQL, Redis"),
    },
    {
        "name": "INETAXIS - Digital Marketing Agency Platform",
        "text": "A collaboration as a backend support specialist providing an intelligent "
                "customer support platform incorporating ticket classification, knowledge "
                "retrieval and automated service workflow for clients found in the heart of "
                "Johannesburg.",
        "links": [
            ("E-Commerce solutions", "https://www.inetaxis.co.za/ecommerce/"),
            ("Website Link", "https://www.inetaxis.co.za/"),
        ],
        "stack": ("Technology Stack", "PHP, WordPress, OpenAI API, MySQL"),
    },
]

REFERENCES = "Available upon request"
