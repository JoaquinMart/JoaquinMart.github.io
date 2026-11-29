"""Genera el CV de Joaquín Martínez (ES y EN) en un formato apto para ATS:
una columna, texto real, títulos de sección estándar, sin tablas, íconos ni texto oculto."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem, KeepTogether
from reportlab.platypus.flowables import HRFlowable

INK = HexColor("#1f2330")
MUTED = HexColor("#4a5060")
ACCENT = HexColor("#a8471f")

name = ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=20, leading=24, textColor=INK)
title = ParagraphStyle("title", fontName="Helvetica", fontSize=11.5, leading=15, textColor=ACCENT, spaceBefore=2)
contact = ParagraphStyle("contact", fontName="Helvetica", fontSize=9.5, leading=13, textColor=MUTED, spaceBefore=4)
h2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=INK, spaceBefore=9, spaceAfter=3)
body = ParagraphStyle("body", fontName="Helvetica", fontSize=10, leading=13.6, textColor=INK)
role = ParagraphStyle("role", fontName="Helvetica-Bold", fontSize=10.5, leading=14, textColor=INK, spaceBefore=3)
meta = ParagraphStyle("meta", fontName="Helvetica", fontSize=9.5, leading=13, textColor=MUTED, spaceAfter=2)
item = ParagraphStyle("item", parent=body, spaceAfter=2)


def bullets(lines):
    return ListFlowable([ListItem(Paragraph(t, item), leftIndent=11, value="•") for t in lines],
                        bulletType="bullet", start="•", leftIndent=11, bulletFontSize=9, bulletOffsetY=-1)


def section(story, text):
    story.append(Paragraph(text.upper(), h2))
    story.append(HRFlowable(width="100%", thickness=0.6, color=HexColor("#c9c4ba"), spaceBefore=0, spaceAfter=5))


DATA = {
    "es": {
        "file": "CV_Joaquin_Martinez_ES.pdf",
        "title": "Desarrollador Full Stack Python | Django · Flask · FastAPI · PostgreSQL",
        "location": "La Plata, Buenos Aires, Argentina",
        "h": ["Perfil profesional", "Experiencia", "Proyectos", "Habilidades técnicas", "Educación", "Idiomas"],
        "profile": "Desarrollador Full Stack con foco en Python (Django, Flask, FastAPI) y bases de datos SQL (PostgreSQL, MySQL). "
                   "Desde 2024 desarrollo y mantengo sistemas de gestión a medida para un centro médico, una distribuidora "
                   "mayorista y comercios minoristas: relevamiento de requerimientos, modelado de datos, backend, "
                   "frontend, testing automatizado y deploy en Linux. Estudiante de Licenciatura en Sistemas en la UNLP. "
                   "En búsqueda de un puesto como desarrollador backend o full stack.",
        "job": "Desarrollador Full Stack Freelance",
        "job_meta": "Trabajo independiente · La Plata, Argentina · 2024 – Actualidad",
        "job_items": [
            "<b>Espacio 32 (centro médico):</b> sistema web de turnos, pacientes, cobros y alquiler de consultorios, con portal público "
            "para que los pacientes reserven y cancelen turnos. Python, Django, PostgreSQL, Tailwind CSS y JavaScript. Deploy en VPS "
            "Linux (Ubuntu) con Nginx, Gunicorn, HTTPS, cron, backups diarios y monitoreo. Roles, auditoría y 157 tests "
            "automatizados. Online: espacio32.duckdns.org.",
            "<b>Sistema de cuentas corrientes (distribuidora mayorista):</b> desarrollé la app de escritorio (Java, JavaFX, MySQL) para "
            "clientes, proveedores, productos y cuentas corrientes, y luego la migré a una aplicación web en Python y Flask sobre la "
            "misma base MySQL, sin pérdida de datos. Reportes PDF, instalador para Windows, backups automáticos y 95 tests "
            "con pytest. En uso diario.",
            "<b>Sistema de stock y listas de precios (comercio minorista):</b> FastAPI, SQLAlchemy, Jinja2 y SQLite. "
            "Precios automáticos por lista (costo, descuentos y dólar), importación masiva desde Excel y migración "
            "desde el sistema anterior.",
            "<b>Gestión comercial con TiendaNube:</b> Django y PostgreSQL. Stock con variantes y depósitos, "
            "ventas por canal, cuentas a cobrar y a pagar, tesorería en pesos y dólares, usuarios con roles e "
            "integración con la API y webhooks de TiendaNube.",
        ],
        "projects": [
            ("Sistema de alimentación hospitalaria · Trabajo integrador, UNLP (2026)",
             "Sistema en equipo para el servicio de alimentación del Hospital de Niños Sor María Ludovica. "
             "Flask, PostgreSQL y Vue.js; Git/GitLab, revisión de código y pytest."),
            ("Gestor de inversiones · Proyecto personal (2025–2026)",
             "App Java/JavaFX migrada a web con Python, Flask y MySQL; cotizaciones de la API de InvertirOnline."),
        ],
        "skills": [
            ("Lenguajes", "Python, Java, JavaScript, SQL, HTML, CSS, Pascal"),
            ("Frameworks y librerías", "Django, Flask, FastAPI, SQLAlchemy, Jinja2, Tailwind CSS, Vue.js, React, Spring Boot, JavaFX, pytest"),
            ("Bases de datos", "PostgreSQL, MySQL, SQLite, modelado de datos, migraciones"),
            ("Infraestructura y herramientas", "Linux, Nginx, Gunicorn, Git, GitHub, GitLab, APIs REST"),
        ],
        "edu": "Licenciatura en Sistemas y Analista Programador Universitario (APU) · Facultad de Informática, Universidad Nacional de La Plata (UNLP)",
        "edu_meta": "En curso",
        "langs": "Español: nativo · Inglés: avanzado · Portugués: intermedio",
    },
    "en": {
        "file": "CV_Joaquin_Martinez_EN.pdf",
        "title": "Full Stack Python Developer | Django · Flask · FastAPI · PostgreSQL",
        "location": "La Plata, Buenos Aires, Argentina",
        "h": ["Summary", "Experience", "Projects", "Technical Skills", "Education", "Languages"],
        "profile": "Full Stack Developer focused on Python (Django, Flask, FastAPI) and SQL databases (PostgreSQL, MySQL). "
                   "Since 2024 I have built and maintained custom business management systems for a medical center, a "
                   "wholesale distributor and retail stores: requirements gathering, data modeling, backend, "
                   "frontend, automated testing and Linux deployment. Information Systems student at UNLP (Argentina). "
                   "Looking for a backend or full stack developer role.",
        "job": "Freelance Full Stack Developer",
        "job_meta": "Self-employed · La Plata, Argentina · 2024 – Present",
        "job_items": [
            "<b>Espacio 32 (medical center):</b> web system for appointments, patients, payments and office rentals, with a public "
            "portal where patients book and cancel appointments. Python, Django, PostgreSQL, Tailwind CSS and JavaScript. Deployed on "
            "a Linux (Ubuntu) VPS with Nginx, Gunicorn, HTTPS, cron jobs, daily backups and monitoring. Roles, audit log and 157 automated "
            "tests. Live: espacio32.duckdns.org.",
            "<b>Running accounts system (wholesale distributor):</b> built the Java, JavaFX and MySQL desktop application for customers, "
            "suppliers, products and running accounts, then migrated it to a Python and Flask web application over the same MySQL "
            "database with zero data loss. PDF reports (ReportLab), Windows installer, automatic backups and 95 pytest tests. In daily use.",
            "<b>Inventory and price list system (retail store):</b> FastAPI, SQLAlchemy, Jinja2 and SQLite. Automatic "
            "pricing per price list from cost, supplier discounts and the USD exchange rate; bulk import from Excel (openpyxl); PDF "
            "quotes; data migration from the legacy system.",
            "<b>Retail management with TiendaNube:</b> Django and PostgreSQL. Inventory with variants and "
            "warehouses, multichannel sales, receivables and payables, treasury in ARS and USD, KPI dashboard, role-based users and "
            "integration with the TiendaNube API and webhooks.",
        ],
        "projects": [
            ("Hospital food service system · University capstone, UNLP (2026)",
             "Team project for the food service of the Sor María Ludovica Children's Hospital. Python and Flask backend with "
             "PostgreSQL and a Vue.js (Vite) portal. Git and GitLab, code reviews and pytest."),
            ("Investment tracker · Personal project (2025–2026)",
             "Java/JavaFX app migrated to Python, Flask and MySQL; quotes from the InvertirOnline API."),
        ],
        "skills": [
            ("Languages", "Python, Java, JavaScript, SQL, HTML, CSS, Pascal"),
            ("Frameworks & libraries", "Django, Flask, FastAPI, SQLAlchemy, Jinja2, Tailwind CSS, Vue.js, React, Spring Boot, JavaFX, pytest"),
            ("Databases", "PostgreSQL, MySQL, SQLite, data modeling, migrations"),
            ("Infrastructure & tools", "Linux, Nginx, Gunicorn, Git, GitHub, GitLab, REST APIs, webhooks, cron"),
        ],
        "edu": "B.S. in Information Systems and University Programmer Analyst (APU) · School of Computer Science, National University of La Plata (UNLP)",
        "edu_meta": "In progress",
        "langs": "Spanish: native · English: advanced · Portuguese: intermediate",
    },
}

CONTACT = ("+54 9 221 624-4378 · jm951659@gmail.com · linkedin.com/in/joaquin-martinez-7031b1362 · "
           "github.com/JoaquinMart · joaquinmart.github.io")


def build(lang, outdir):
    d = DATA[lang]
    doc = SimpleDocTemplate(f"{outdir}/{d['file']}", pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                            topMargin=15 * mm, bottomMargin=15 * mm,
                            title=f"Joaquín Martínez - {d['title'].split('|')[0].strip()}",
                            author="Joaquín Martínez", subject=d["title"],
                            keywords="Python, Django, Flask, FastAPI, PostgreSQL, MySQL, SQL, JavaScript, Full Stack, Backend, Linux, Git, Java")
    s = [Paragraph("Joaquín Martínez", name), Paragraph(d["title"], title),
         Paragraph(f"{d['location']} · {CONTACT}", contact)]
    h = d["h"]
    section(s, h[0]); s.append(Paragraph(d["profile"], body))
    section(s, h[1])
    s.append(Paragraph(d["job"], role)); s.append(Paragraph(d["job_meta"], meta)); s.append(bullets(d["job_items"]))
    section(s, h[2])
    for t, txt in d["projects"]:
        s.append(KeepTogether([Paragraph(t, role), Paragraph(txt, item)]))
    section(s, h[3])
    s.append(bullets([f"<b>{k}:</b> {v}" for k, v in d["skills"]]))
    section(s, h[4]); s.append(Paragraph(f"<b>{d['edu']}</b> · {d['edu_meta']}", body))
    section(s, h[5]); s.append(Paragraph(d["langs"], body))
    doc.build(s)


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    for lang in DATA:
        build(lang, out)
        print("ok", lang)
