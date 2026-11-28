import os
import subprocess

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RESUMES_DIR = os.path.join(BASE_DIR, "resumes")
os.makedirs(RESUMES_DIR, exist_ok=True)

CHROME_EXE = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

COMMON_CSS = """
@page {
    size: A4;
    margin: 14mm 15mm;
}
body {
    font-family: 'Segoe UI', Arial, Helvetica, sans-serif;
    color: #1f2937;
    font-size: 10pt;
    line-height: 1.42;
    margin: 0;
    padding: 0;
}
.header {
    text-align: center;
    border-bottom: 2px solid #1e40af;
    padding-bottom: 8px;
    margin-bottom: 10px;
}
.header h1 {
    margin: 0;
    font-size: 18pt;
    letter-spacing: 1px;
    color: #0f172a;
}
.header .role-tag {
    font-size: 10.5pt;
    font-weight: 600;
    color: #1e40af;
    margin: 2px 0 4px 0;
}
.header .contact {
    font-size: 9.5pt;
    color: #374151;
}
h2 {
    font-size: 11pt;
    color: #1e40af;
    text-transform: uppercase;
    letter-spacing: 0.6px;
    border-bottom: 1px solid #cbd5e1;
    padding-bottom: 2px;
    margin: 11px 0 6px 0;
}
p {
    margin: 0 0 6px 0;
}
.skills-table {
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 4px;
}
.skills-table td {
    padding: 2px 4px 2px 0;
    vertical-align: top;
    font-size: 9.6pt;
}
.skills-table td.cat {
    width: 155px;
    font-weight: 700;
    color: #111827;
}
.job-header {
    display: flex;
    justify-content: space-between;
    font-weight: 700;
    font-size: 10pt;
    color: #111827;
    margin-top: 6px;
}
.company-line {
    display: flex;
    justify-content: space-between;
    font-style: italic;
    font-size: 9.5pt;
    color: #4b5563;
    margin-bottom: 3px;
}
ul {
    margin: 3px 0 7px 0;
    padding-left: 18px;
}
li {
    margin-bottom: 3px;
}
.proj-title {
    font-weight: 700;
    color: #111827;
    margin-top: 5px;
}
"""

FULLSTACK_HTML = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>{COMMON_CSS}</style>
</head>
<body>
<div class="header">
    <h1>DATTI MANIKANTA</h1>
    <div class="role-tag">Java Full Stack Developer | Spring Boot, Microservices, Angular &amp; React.js</div>
    <div class="contact">dattimanikanta22@gmail.com | +91 8555924573 | Visakhapatnam, India</div>
</div>

<h2>Professional Summary</h2>
<p>
    Results-driven <strong>Java Full Stack Developer</strong> with nearly <strong>4 years of experience</strong> designing, developing, and deploying scalable enterprise web applications. Proven expertise across backend engineering (<strong>Java, Spring Boot, Spring MVC, Microservices, Hibernate/JPA, RESTful APIs, Kafka, Redis</strong>) and modern frontend development (<strong>Angular, React.js, JavaScript, HTML5, CSS3</strong>). Experienced with relational databases (<strong>Oracle DB, PostgreSQL, MySQL</strong>), containerization (<strong>Docker</strong>), and cloud/CI-CD workflows (<strong>AWS, Git, Maven, JUnit</strong>).
</p>

<h2>Technical Skills</h2>
<table class="skills-table">
    <tr><td class="cat">Backend &amp; Frameworks:</td><td>Java (8/11/17), Spring Boot, Spring MVC, Spring Security, Hibernate / JPA, Microservices, RESTful APIs, Servlets, JDBC</td></tr>
    <tr><td class="cat">Frontend Technologies:</td><td>Angular, React.js, JavaScript, TypeScript, HTML5, CSS3, JSP</td></tr>
    <tr><td class="cat">Messaging &amp; Caching:</td><td>Apache Kafka, Redis</td></tr>
    <tr><td class="cat">Databases:</td><td>Oracle DB (SQL, PL/SQL), PostgreSQL, MySQL</td></tr>
    <tr><td class="cat">DevOps, Cloud &amp; Tools:</td><td>Docker, AWS, CI/CD, Git, GitHub, Maven, JUnit, Apache Tomcat, Linux, IntelliJ IDEA</td></tr>
</table>

<h2>Professional Experience</h2>

<div class="job-header">
    <span>Software Engineer (Java Full Stack)</span>
    <span>July 2025 – Present</span>
</div>
<div class="company-line">
    <span>Fluentgrid Ltd.</span>
    <span>Visakhapatnam, India</span>
</div>
<ul>
    <li>Drive full-stack development on the Monitoring and Tracking System (MATS) for the power distribution sector across multiple DISCOM regions.</li>
    <li>Design and implement end-to-end workflows and responsive UI modules for Provisional and Final Assessment Order (PAO/FAO) processing.</li>
    <li>Architect scalable backend services using <strong>Spring Boot, Microservices, Hibernate/JPA, and RESTful APIs</strong> integrated with modern frontend views.</li>
    <li>Optimize complex <strong>Oracle DB</strong> SQL/PL-SQL queries and caching strategies to ensure high-performance data processing and low-latency reporting.</li>
    <li>Resolve production issues through root-cause debugging, performance tuning, and automated unit testing (<strong>JUnit</strong>) to maintain high system reliability.</li>
</ul>

<div class="job-header">
    <span>Java Full Stack Developer</span>
    <span>Jan 2023 – June 2025</span>
</div>
<div class="company-line">
    <span>AtriBiz Solutions LLP</span>
    <span>Visakhapatnam, India</span>
</div>
<ul>
    <li>Developed and maintained enterprise web applications leveraging <strong>Spring Boot, Spring MVC, Spring Security, and Hibernate</strong>.</li>
    <li>Built responsive, component-driven user interfaces using <strong>Angular, React.js, HTML5, CSS3, and JavaScript</strong>.</li>
    <li>Architected secure <strong>RESTful APIs</strong> and event-driven integrations for seamless cross-system communication.</li>
    <li>Boosted application performance by <strong>30%</strong> through targeted backend logic optimization and SQL query tuning.</li>
    <li>Engineered real-time analytics dashboards and managed <strong>MySQL / PostgreSQL</strong> schemas for reliable data storage and retrieval.</li>
</ul>

<h2>Key Projects</h2>
<div class="proj-title">MATS Module (APEPDCL Project)</div>
<ul>
    <li>Developed a real-time monitoring and compliance tracking web platform for electricity assessment, case handling, and payment workflows with hierarchical DISCOM reporting.</li>
</ul>
<div class="proj-title">Image Processing System</div>
<ul>
    <li>Built a secure web-based platform for remote viewing of DICOM medical images, eliminating dependency on desktop viewers and improving accessibility.</li>
</ul>
<div class="proj-title">Office Management System</div>
<ul>
    <li>Engineered an internal task-tracking and resource management platform featuring interactive data visualization dashboards.</li>
</ul>

<h2>Certifications &amp; Awards</h2>
<ul>
    <li><strong>Best Employee Award:</strong> AtriBiz Solutions LLP (2024) – Recognized for outstanding engineering performance and timely delivery.</li>
    <li><strong>Certification:</strong> Java Programming, Naresh IT (2022).</li>
</ul>
</body>
</html>
"""

BACKEND_HTML = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>{COMMON_CSS}</style>
</head>
<body>
<div class="header">
    <h1>DATTI MANIKANTA</h1>
    <div class="role-tag">Java Backend Developer | Spring Boot, Microservices, Kafka &amp; Distributed Systems</div>
    <div class="contact">dattimanikanta22@gmail.com | +91 8555924573 | Visakhapatnam, India</div>
</div>

<h2>Professional Summary</h2>
<p>
    Backend-focused <strong>Java Software Engineer</strong> with nearly <strong>4 years of experience</strong> architecting, optimizing, and scaling enterprise backend services using <strong>Java, Spring Boot, Spring MVC, Spring Security, Hibernate/JPA, and Microservices</strong>. Skilled in designing high-throughput <strong>RESTful APIs</strong>, asynchronous messaging (<strong>Kafka</strong>), caching (<strong>Redis</strong>), database performance tuning (<strong>Oracle DB, PostgreSQL, MySQL</strong>), and containerized deployments (<strong>Docker, AWS, CI/CD</strong>).
</p>

<h2>Technical Skills</h2>
<table class="skills-table">
    <tr><td class="cat">Core &amp; Frameworks:</td><td>Java (8/11/17), Spring Boot, Spring MVC, Spring Security, Hibernate / JPA, Microservices, RESTful APIs, Servlets, JDBC</td></tr>
    <tr><td class="cat">Messaging &amp; Caching:</td><td>Apache Kafka, Redis</td></tr>
    <tr><td class="cat">Databases:</td><td>Oracle DB (SQL, PL/SQL), PostgreSQL, MySQL</td></tr>
    <tr><td class="cat">Testing &amp; DevOps:</td><td>JUnit, Docker, AWS, CI/CD, Git, GitHub, Maven, Apache Tomcat, Linux</td></tr>
    <tr><td class="cat">Frontend (Working):</td><td>JavaScript, Angular, React.js, HTML5, CSS3, JSP</td></tr>
</table>

<h2>Professional Experience</h2>

<div class="job-header">
    <span>Software Engineer (Java Backend)</span>
    <span>July 2025 – Present</span>
</div>
<div class="company-line">
    <span>Fluentgrid Ltd.</span>
    <span>Visakhapatnam, India</span>
</div>
<ul>
    <li>Spearhead backend service development on the Monitoring and Tracking System (MATS) for the power distribution sector across multiple DISCOM regions.</li>
    <li>Architect and deploy scalable <strong>Spring Boot Microservices</strong> supporting end-to-end Provisional and Final Assessment Order (PAO/FAO) processing workflows.</li>
    <li>Optimize complex <strong>Oracle DB</strong> SQL queries, indexing, and stored procedures to reduce latency on high-volume enterprise datasets.</li>
    <li>Implement role-based access control, transaction management, and fault-tolerant API error handling to ensure maximum system uptime.</li>
    <li>Troubleshoot critical production issues through log analysis, debugging, and <strong>JUnit</strong> regression testing.</li>
</ul>

<div class="job-header">
    <span>Java Developer</span>
    <span>Jan 2023 – June 2025</span>
</div>
<div class="company-line">
    <span>AtriBiz Solutions LLP</span>
    <span>Visakhapatnam, India</span>
</div>
<ul>
    <li>Engineered and maintained enterprise backend applications using <strong>Java, Spring Boot, Spring MVC, Spring Security, and Hibernate/JPA</strong>.</li>
    <li>Boosted overall application performance by <strong>30%</strong> through targeted backend service refactoring and database query optimization.</li>
    <li>Designed and implemented secure <strong>RESTful APIs</strong> facilitating reliable integration between internal microservices and third-party systems.</li>
    <li>Managed <strong>MySQL and PostgreSQL</strong> database schemas, ensuring data integrity, ACID compliance, and efficient retrieval for real-time analytics.</li>
</ul>

<h2>Key Projects</h2>
<div class="proj-title">MATS Module (APEPDCL Project)</div>
<ul>
    <li>Architected automated backend workflows for electricity compliance tracking, assessment order generation, and hierarchical reporting across DISCOMs.</li>
</ul>
<div class="proj-title">Image Processing System</div>
<ul>
    <li>Built a secure backend service layer for remote DICOM medical image streaming and access control, replacing localized desktop viewers.</li>
</ul>
<div class="proj-title">Office Management System</div>
<ul>
    <li>Developed backend APIs and reporting pipelines for internal task tracking, resource allocation, and analytics dashboards.</li>
</ul>

<h2>Certifications &amp; Awards</h2>
<ul>
    <li><strong>Best Employee Award:</strong> AtriBiz Solutions LLP (2024) – Recognized for outstanding backend engineering performance and timely delivery.</li>
    <li><strong>Certification:</strong> Java Programming, Naresh IT (2022).</li>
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
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if os.path.exists(html_path):
        os.remove(html_path)

if __name__ == "__main__":
    fs_pdf = os.path.join(RESUMES_DIR, "Manikanta_Datti_Java_FullStack_Resume.pdf")
    be_pdf = os.path.join(RESUMES_DIR, "Manikanta_Datti_Java_Backend_Resume.pdf")
    html_to_pdf(FULLSTACK_HTML, fs_pdf)
    html_to_pdf(BACKEND_HTML, be_pdf)
    print("Generated:", fs_pdf, os.path.getsize(fs_pdf))
    print("Generated:", be_pdf, os.path.getsize(be_pdf))
