import os
import subprocess

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RESUMES_DIR = os.path.join(BASE_DIR, "resumes")
os.makedirs(RESUMES_DIR, exist_ok=True)

CHROME_EXE = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

PRO_CSS = """
@page {
    size: A4;
    margin: 8mm 10.5mm;
}
* {
    box-sizing: border-box;
}
body {
    font-family: 'Segoe UI', 'Calibri', Arial, sans-serif;
    color: #1e293b;
    font-size: 8.8pt;
    line-height: 1.3;
    margin: 0;
    padding: 0;
}
.hero {
    background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 100%);
    color: #ffffff;
    padding: 10px 15px;
    border-radius: 5px;
    margin-bottom: 7px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.hero-left h1 {
    margin: 0;
    font-size: 16.5pt;
    letter-spacing: 0.8px;
    font-weight: 700;
    color: #ffffff;
}
.hero-left .subtitle {
    font-size: 9.4pt;
    color: #93c5fd;
    font-weight: 600;
    margin-top: 2px;
}
.hero-right {
    text-align: right;
    font-size: 8.4pt;
    line-height: 1.4;
    color: #e2e8f0;
}
.summary-box {
    background: #f8fafc;
    border-left: 3.5px solid #1e3a8a;
    padding: 6px 10px;
    margin-bottom: 7px;
    border-radius: 0 4px 4px 0;
    font-size: 8.7pt;
    color: #334155;
}
h2 {
    font-size: 9.4pt;
    color: #0f172a;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    border-bottom: 1.5px solid #1e3a8a;
    padding-bottom: 2px;
    margin: 6px 0 4px 0;
    font-weight: 700;
}
.skills-grid {
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 3px;
}
.skills-grid td {
    padding: 2px 6px 2px 0;
    vertical-align: top;
    font-size: 8.5pt;
}
.skills-grid td.cat {
    width: 140px;
    font-weight: 700;
    color: #1e3a8a;
}
.job-block {
    margin-bottom: 5px;
}
.job-top {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
}
.job-title {
    font-weight: 700;
    font-size: 9.3pt;
    color: #0f172a;
}
.job-date {
    font-weight: 600;
    font-size: 8.5pt;
    color: #1e3a8a;
}
.company-row {
    display: flex;
    justify-content: space-between;
    font-size: 8.5pt;
    color: #475569;
    font-weight: 600;
    margin-bottom: 2px;
}
ul {
    margin: 2px 0 4px 0;
    padding-left: 15px;
}
li {
    margin-bottom: 1.8px;
}
.proj-grid {
    margin-top: 2px;
}
.proj-item {
    margin-bottom: 3.5px;
}
.proj-name {
    font-weight: 700;
    color: #0f172a;
    font-size: 8.8pt;
}
.proj-tech {
    font-size: 8pt;
    color: #1e3a8a;
    font-weight: 600;
}
.bottom-row {
    display: flex;
    gap: 14px;
}
.bottom-col {
    flex: 1;
}
"""

FULLSTACK_HTML = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>{PRO_CSS}</style>
</head>
<body>
<div class="hero">
    <div class="hero-left">
        <h1>DATTI MANIKANTA</h1>
        <div class="subtitle">Java Full Stack Developer | Spring Boot, Microservices, Angular &amp; React.js</div>
    </div>
    <div class="hero-right">
        <div>dattimanikanta22@gmail.com</div>
        <div>+91 8555924573</div>
        <div>Visakhapatnam, India (Open to Relocate)</div>
    </div>
</div>

<div class="summary-box">
    <strong>Java Full Stack Software Engineer</strong> with <strong>4 years of experience</strong> architecting, developing, and scaling enterprise web applications. Deep expertise in backend systems (<strong>Java 8/11/17, Spring Boot, Spring MVC, Spring Security, Hibernate/JPA, Microservices, Kafka, Redis</strong>) paired with modern frontend frameworks (<strong>Angular, React.js, TypeScript, JavaScript</strong>). Proven track record of <strong>30% performance optimization</strong>, high-throughput <strong>Oracle/PostgreSQL/MySQL</strong> tuning, and containerized deployments (<strong>Docker, AWS, CI/CD</strong>).
</div>

<h2>Core Technical Skills</h2>
<table class="skills-grid">
    <tr><td class="cat">Backend &amp; Architecture:</td><td>Java (8/11/17), Spring Boot, Spring MVC, Spring Security, Hibernate / JPA, Microservices, RESTful APIs, Servlets, JDBC</td></tr>
    <tr><td class="cat">Frontend Engineering:</td><td>Angular, React.js, JavaScript (ES6+), TypeScript, HTML5, CSS3, JSP</td></tr>
    <tr><td class="cat">Messaging &amp; Caching:</td><td>Apache Kafka, Redis</td></tr>
    <tr><td class="cat">Databases:</td><td>Oracle DB (SQL, PL/SQL), PostgreSQL, MySQL</td></tr>
    <tr><td class="cat">Cloud, DevOps &amp; QA:</td><td>Docker, AWS, CI/CD, Git, GitHub, Maven, JUnit, Apache Tomcat, Linux, IntelliJ IDEA</td></tr>
</table>

<h2>Professional Experience</h2>

<div class="job-block">
    <div class="job-top">
        <span class="job-title">Software Engineer — Java Full Stack</span>
        <span class="job-date">July 2025 – Present</span>
    </div>
    <div class="company-row">
        <span>Fluentgrid Ltd.</span>
        <span>Visakhapatnam, India</span>
    </div>
    <ul>
        <li>Spearhead full-stack development of the <strong>Monitoring and Tracking System (MATS)</strong> serving multiple power distribution (DISCOM) regions with real-time compliance tracking.</li>
        <li>Design and deliver end-to-end <strong>Spring Boot Microservices</strong> and responsive UI workflows for Provisional &amp; Final Assessment Order (PAO/FAO) processing.</li>
        <li>Optimize complex <strong>Oracle DB SQL/PL-SQL</strong> queries and caching layers, significantly reducing report latency across high-volume enterprise datasets.</li>
        <li>Implement role-based access control, hierarchical regional reporting, and automated <strong>JUnit</strong> test coverage while resolving critical production incidents.</li>
    </ul>
</div>

<div class="job-block">
    <div class="job-top">
        <span class="job-title">Java Full Stack Developer</span>
        <span class="job-date">Jan 2023 – June 2025</span>
    </div>
    <div class="company-row">
        <span>AtriBiz Solutions LLP</span>
        <span>Visakhapatnam, India</span>
    </div>
    <ul>
        <li>Engineered and scaled enterprise web applications using <strong>Java, Spring Boot, Spring MVC, Spring Security, and Hibernate/JPA</strong>.</li>
        <li>Built modular, responsive user interfaces with <strong>Angular, React.js, JavaScript, HTML5, and CSS3</strong> integrated with secure <strong>RESTful APIs</strong>.</li>
        <li>Boosted overall application performance by <strong>30%</strong> through targeted backend refactoring, API response tuning, and <strong>MySQL / PostgreSQL</strong> query optimization.</li>
        <li>Delivered real-time analytics dashboards and event-driven cross-system integrations in an Agile delivery environment.</li>
    </ul>
</div>

<h2>Key Enterprise Projects</h2>
<div class="proj-grid">
    <div class="proj-item">
        <span class="proj-name">EPCCB (Electric Power Billing &amp; Complaint System – HT Module)</span> <span class="proj-tech">[Oct 2025 – Present | Java, Spring Boot, JSP, Oracle SQL]</span>
        <ul>
            <li>Debugged end-to-end HT billing workflows across meter readings, sub-meter configurations, and bill generation; resolved multi-table SQL inconsistencies, validated calculations against business rules, and contributed to migrating legacy JSP modules to Spring Boot with minimal production downtime.</li>
        </ul>
    </div>
    <div class="proj-item">
        <span class="proj-name">MATS Module (APEPDCL Power Compliance Platform)</span> <span class="proj-tech">[Java, Spring Boot, Microservices, Oracle PL/SQL, Angular]</span>
        <ul>
            <li>Built automated assessment workflows, payment tracking, and multi-tier DISCOM hierarchical dashboards improving operational turnaround.</li>
        </ul>
    </div>
    <div class="proj-item">
        <span class="proj-name">Remote DICOM Image Processing System</span> <span class="proj-tech">[Java, Spring Boot, REST APIs, React.js]</span>
        <ul>
            <li>Developed a secure browser-based medical imaging platform enabling remote DICOM viewing and eliminating local desktop viewer dependencies.</li>
        </ul>
    </div>
    <div class="proj-item">
        <span class="proj-name">Enterprise Office Management System</span> <span class="proj-tech">[Spring MVC, Hibernate, MySQL, JavaScript]</span>
        <ul>
            <li>Engineered internal task-tracking, resource allocation, and interactive reporting dashboards for cross-team visibility.</li>
        </ul>
    </div>
</div>

<h2>Awards &amp; Certifications</h2>
<ul>
    <li><strong>Champ Igniter Award (Q1 2026–2027)</strong> — Fluentgrid Ltd., recognized for attaining an outstanding performance level.</li>
    <li><strong>Best Employee Award (2024)</strong> — AtriBiz Solutions LLP, recognized for outstanding engineering quality and timely project delivery.</li>
    <li><strong>Java Programming Certification (2022)</strong> — Naresh i Technologies.</li>
</ul>
</body>
</html>
"""

BACKEND_HTML = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>{PRO_CSS}</style>
</head>
<body>
<div class="hero">
    <div class="hero-left">
        <h1>DATTI MANIKANTA</h1>
        <div class="subtitle">Java Backend Developer | Spring Boot, Microservices, Kafka &amp; Distributed Systems</div>
    </div>
    <div class="hero-right">
        <div>dattimanikanta22@gmail.com</div>
        <div>+91 8555924573</div>
        <div>Visakhapatnam, India (Open to Relocate)</div>
    </div>
</div>

<div class="summary-box">
    Backend-focused <strong>Java Software Engineer</strong> with <strong>4 years of experience</strong> architecting, optimizing, and scaling high-availability enterprise services using <strong>Java 8/11/17, Spring Boot, Spring MVC, Spring Security, Hibernate/JPA, and Microservices</strong>. Specialized in designing resilient <strong>RESTful APIs</strong>, asynchronous event pipelines (<strong>Apache Kafka</strong>), distributed caching (<strong>Redis</strong>), database performance tuning (<strong>Oracle DB, PostgreSQL, MySQL</strong>), and containerized deployments (<strong>Docker, AWS, CI/CD</strong>).
</div>

<h2>Core Technical Skills</h2>
<table class="skills-grid">
    <tr><td class="cat">Backend &amp; Frameworks:</td><td>Java (8/11/17), Spring Boot, Spring MVC, Spring Security, Hibernate / JPA, Microservices, RESTful APIs, Servlets, JDBC</td></tr>
    <tr><td class="cat">Messaging &amp; Caching:</td><td>Apache Kafka, Redis</td></tr>
    <tr><td class="cat">Databases:</td><td>Oracle DB (SQL, PL/SQL), PostgreSQL, MySQL</td></tr>
    <tr><td class="cat">DevOps, Cloud &amp; QA:</td><td>JUnit, Docker, AWS, CI/CD, Git, GitHub, Maven, Apache Tomcat, Linux, IntelliJ IDEA</td></tr>
    <tr><td class="cat">Frontend (Working):</td><td>JavaScript, Angular, React.js, HTML5, CSS3, JSP</td></tr>
</table>

<h2>Professional Experience</h2>

<div class="job-block">
    <div class="job-top">
        <span class="job-title">Software Engineer — Java Backend</span>
        <span class="job-date">July 2025 – Present</span>
    </div>
    <div class="company-row">
        <span>Fluentgrid Ltd.</span>
        <span>Visakhapatnam, India</span>
    </div>
    <ul>
        <li>Spearhead backend architecture for the <strong>Monitoring and Tracking System (MATS)</strong> supporting mission-critical power distribution workflows across multiple DISCOMs.</li>
        <li>Architect and deploy scalable <strong>Spring Boot Microservices</strong> powering Provisional &amp; Final Assessment Order (PAO/FAO) processing and compliance reporting.</li>
        <li>Optimize complex <strong>Oracle DB SQL/PL-SQL</strong> queries, indexing, and stored procedures to minimize latency on high-volume transactional data.</li>
        <li>Enforce role-based security, transactional integrity, fault-tolerant API exception handling, and <strong>JUnit</strong> regression suites for high uptime.</li>
    </ul>
</div>

<div class="job-block">
    <div class="job-top">
        <span class="job-title">Java Developer</span>
        <span class="job-date">Jan 2023 – June 2025</span>
    </div>
    <div class="company-row">
        <span>AtriBiz Solutions LLP</span>
        <span>Visakhapatnam, India</span>
    </div>
    <ul>
        <li>Engineered and maintained enterprise backend platforms using <strong>Java, Spring Boot, Spring MVC, Spring Security, and Hibernate/JPA</strong>.</li>
        <li>Boosted overall application throughput by <strong>30%</strong> through targeted service-layer refactoring, connection pooling, and SQL query optimization.</li>
        <li>Designed secure <strong>RESTful APIs</strong> enabling reliable data exchange between internal microservices and external enterprise systems.</li>
        <li>Managed <strong>MySQL and PostgreSQL</strong> schemas, ensuring ACID compliance, data integrity, and fast retrieval for real-time analytics.</li>
    </ul>
</div>

<h2>Key Enterprise Projects</h2>
<div class="proj-grid">
    <div class="proj-item">
        <span class="proj-name">EPCCB (Electric Power Billing &amp; Complaint System – HT Module)</span> <span class="proj-tech">[Oct 2025 – Present | Java, Spring Boot, JSP, Oracle SQL]</span>
        <ul>
            <li>Debugged end-to-end HT billing workflows across meter readings, sub-meter configurations, and bill generation; resolved multi-table SQL inconsistencies, validated calculations against business rules, and contributed to migrating legacy JSP modules to Spring Boot with minimal production downtime.</li>
        </ul>
    </div>
    <div class="proj-item">
        <span class="proj-name">MATS Module (APEPDCL Power Compliance Platform)</span> <span class="proj-tech">[Java, Spring Boot, Microservices, Oracle PL/SQL]</span>
        <ul>
            <li>Architected backend workflows for electricity compliance tracking, automated assessment generation, and hierarchical DISCOM reporting.</li>
        </ul>
    </div>
    <div class="proj-item">
        <span class="proj-name">Remote DICOM Image Processing Service</span> <span class="proj-tech">[Java, Spring Boot, REST APIs, Security]</span>
        <ul>
            <li>Built a secure backend streaming and access-control service for remote DICOM medical imaging, eliminating desktop viewer dependencies.</li>
        </ul>
    </div>
    <div class="proj-item">
        <span class="proj-name">Enterprise Office Management System</span> <span class="proj-tech">[Spring MVC, Hibernate, MySQL]</span>
        <ul>
            <li>Developed RESTful backend APIs and data aggregation pipelines for internal task tracking, resource allocation, and reporting.</li>
        </ul>
    </div>
</div>

<h2>Awards &amp; Certifications</h2>
<ul>
    <li><strong>Champ Igniter Award (Q1 2026–2027)</strong> — Fluentgrid Ltd., recognized for attaining an outstanding performance level.</li>
    <li><strong>Best Employee Award (2024)</strong> — AtriBiz Solutions LLP, recognized for outstanding backend engineering quality and timely delivery.</li>
    <li><strong>Java Programming Certification (2022)</strong> — Naresh i Technologies.</li>
</ul>
</body>
</html>
"""

def html_to_pdf(html_content, pdf_path):
    html_path = pdf_path.replace(".pdf", ".html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    cmd = [
        CHROME_EXE,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        f"file:///{html_path.replace(os.sep, '/')}"
    ]
    kwargs = {"check": True, "stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL}
    if os.name == "nt":
        kwargs["creationflags"] = 0x08000000
    subprocess.run(cmd, **kwargs)
    if os.path.exists(html_path):
        os.remove(html_path)

ROLE_PROFILES = {
    "angular_fullstack": {
        "filename": "Manikanta_Datti_Java_Angular_Resume.pdf",
        "template": "fullstack",
        "subtitle": "Java Angular Full Stack Developer | Spring Boot, Microservices &amp; TypeScript",
        "frontend": "Angular, TypeScript, JavaScript (ES6+), React.js, HTML5, CSS3, JSP"
    },
    "react_fullstack": {
        "filename": "Manikanta_Datti_Java_React_Resume.pdf",
        "template": "fullstack",
        "subtitle": "Java React Full Stack Developer | Spring Boot, Microservices &amp; React.js",
        "frontend": "React.js, JavaScript (ES6+), TypeScript, Angular, HTML5, CSS3, JSP"
    },
    "fullstack": {
        "filename": "Manikanta_Datti_Java_FullStack_Resume.pdf",
        "template": "fullstack",
        "subtitle": "Java Full Stack Developer | Spring Boot, Microservices, Angular &amp; React.js",
        "frontend": "Angular, React.js, JavaScript (ES6+), TypeScript, HTML5, CSS3, JSP"
    },
    "backend": {
        "filename": "Manikanta_Datti_Java_Backend_Resume.pdf",
        "template": "backend",
        "subtitle": "Java Backend Developer | Spring Boot, Microservices, Kafka &amp; Distributed Systems",
        "frontend": "JavaScript, Angular, React.js, HTML5, CSS3, JSP"
    },
    "sde": {
        "filename": "Manikanta_Datti_Software_Engineer_Resume.pdf",
        "template": "backend",
        "subtitle": "Software Engineer | Java, Spring Boot, Microservices, REST APIs &amp; Cloud",
        "frontend": "Angular, React.js, JavaScript, HTML5, CSS3, JSP"
    }
}

def classify_role_key(job_title):
    t = (job_title or "").lower()
    if "angular" in t:
        return "angular_fullstack"
    if "react" in t:
        return "react_fullstack"
    if any(k in t for k in ("full stack", "fullstack", "full-stack", "fsd")):
        return "fullstack"
    if any(k in t for k in ("software engineer", "software developer", "sde")) and "java" not in t and "spring" not in t and "backend" not in t:
        return "sde"
    return "backend"

def generate_role_tailored_resume(job_title):
    """Return (role_key, pdf_path) tailored to the exact job title, generating PDF if needed."""
    role_key = classify_role_key(job_title)
    cfg = ROLE_PROFILES[role_key]
    pdf_path = os.path.join(RESUMES_DIR, cfg["filename"])
    if not os.path.exists(pdf_path):
        base_html = FULLSTACK_HTML if cfg["template"] == "fullstack" else BACKEND_HTML
        if cfg["template"] == "fullstack":
            html = base_html.replace(
                "Java Full Stack Developer | Spring Boot, Microservices, Angular &amp; React.js",
                cfg["subtitle"]
            ).replace(
                "Angular, React.js, JavaScript (ES6+), TypeScript, HTML5, CSS3, JSP",
                cfg["frontend"]
            )
        else:
            html = base_html.replace(
                "Java Backend Developer | Spring Boot, Microservices, Kafka &amp; Distributed Systems",
                cfg["subtitle"]
            ).replace(
                "JavaScript, Angular, React.js, HTML5, CSS3, JSP",
                cfg["frontend"]
            )
        html_to_pdf(html, pdf_path)
    return role_key, pdf_path

if __name__ == "__main__":
    for key in ROLE_PROFILES:
        cfg = ROLE_PROFILES[key]
        p = os.path.join(RESUMES_DIR, cfg["filename"])
        if os.path.exists(p):
            os.remove(p)
    for title in [
        "Java Angular Developer",
        "Java React Fullstack Developer",
        "Java Full Stack Developer",
        "Java Backend Developer",
        "Software Engineer"
    ]:
        rk, path = generate_role_tailored_resume(title)
        print(f"Generated [{rk}]: {path} ({os.path.getsize(path)} bytes)")
