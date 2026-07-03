import streamlit as st
import PyPDF2
import os

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, Image
from reportlab.lib.styles import getSampleStyleSheet

st.set_page_config(page_title="AI Resume App")

# 🔥 MENU
menu = st.sidebar.selectbox("Menu", ["Resume Builder", "Resume Analyzer"])

st.title("🚀 Resume Builder + Analyzer")

# =========================
# 📄 PDF TEXT EXTRACT
# =========================
def extract_text_from_pdf(uploaded_file):
    text = ""
    try:
        reader = PyPDF2.PdfReader(uploaded_file)
        for page in reader.pages:
            t = page.extract_text()
            if t:
                text += t
    except:
        st.error("Error reading PDF")
    return text

# =========================
# 📊 ANALYZER FUNCTION
# =========================
def analyze_resume(text):
    skills_list = ["python", "sql", "machine learning", "excel", "tableau"]

    found = []
    for skill in skills_list:
        if skill in text.lower():
            found.append(skill)

    st.subheader("✅ Skills Found")
    st.write(found)

    score = int((len(found) / len(skills_list)) * 100)

    st.subheader("📊 Resume Score")
    st.progress(score)
    st.write(f"{score}% Match")

    missing = list(set(skills_list) - set(found))

    st.subheader("❌ Missing Skills")
    st.write(missing)

    if score > 70:
        st.success("Strong Resume 💪")
    elif score > 40:
        st.warning("Improve skills ⚠️")
    else:
        st.error("Needs Improvement ❌")

# =========================
# 🧾 RESUME BUILDER
# =========================
if menu == "Resume Builder":
    st.header("💎 Final Resume Builder")

    name = st.text_input("Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone")
    linkedin = st.text_input("LinkedIn")

    photo = st.file_uploader("Upload Photo", type=["jpg", "png", "jpeg"])

    skills = st.text_area("Skills (comma separated)")
    education = st.text_area("Education")
    projects = st.text_area("Projects")
    certifications = st.text_area("Certifications")
    objective = st.text_area("Objective")

    if st.button("Generate Resume"):

        pdf_file = "final_resume.pdf"
        doc = SimpleDocTemplate(pdf_file)
        styles = getSampleStyleSheet()

        elements = []

        # HEADER WITH PHOTO
        if photo:
            with open("temp.jpg", "wb") as f:
                f.write(photo.read())

            img = Image("temp.jpg", width=80, height=80)

            header = Table([
                [Paragraph(f"<b><font size=18>{name}</font></b>", styles["Normal"]), img]
            ], colWidths=[400, 100])

        else:
            header = Table([
                [Paragraph(f"<b><font size=18>{name}</font></b>", styles["Normal"]), ""]
            ])

        elements.append(header)
        elements.append(Spacer(1, 10))

        # CONTACT
        contact_text = f"<b>Email:</b> {email} <br/> <b>Phone:</b> {phone} <br/> <b>LinkedIn:</b> {linkedin}"
        elements.append(Paragraph(contact_text, styles["Normal"]))
        elements.append(Spacer(1, 12))

        # SKILLS
        elements.append(Paragraph("<b>SKILLS</b>", styles["Normal"]))
        for s in skills.split(","):
            elements.append(Paragraph("• " + s.strip(), styles["Normal"]))
        elements.append(Spacer(1, 10))

        # EDUCATION
        elements.append(Paragraph("<b>EDUCATION</b>", styles["Normal"]))
        for e in education.split("\n"):
            elements.append(Paragraph("• " + e, styles["Normal"]))
        elements.append(Spacer(1, 10))

        # PROJECTS
        elements.append(Paragraph("<b>PROJECTS</b>", styles["Normal"]))
        for p in projects.split("\n"):
            elements.append(Paragraph("• " + p, styles["Normal"]))
        elements.append(Spacer(1, 10))

        # CERTIFICATIONS
        elements.append(Paragraph("<b>CERTIFICATIONS</b>", styles["Normal"]))
        for c in certifications.split("\n"):
            elements.append(Paragraph("• " + c, styles["Normal"]))
        elements.append(Spacer(1, 10))

        # OBJECTIVE (LAST)
        elements.append(Paragraph("<b>OBJECTIVE</b>", styles["Normal"]))
        elements.append(Paragraph(objective, styles["Normal"]))

        doc.build(elements)

        if os.path.exists("temp.jpg"):
            os.remove("temp.jpg")

        with open(pdf_file, "rb") as f:
            st.download_button("📄 Download Final Resume", f, file_name="final_resume.pdf")


# =========================
# 📊 RESUME ANALYZER
# =========================
elif menu == "Resume Analyzer":
    st.header("📊 Resume Analyzer")

    uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

    if uploaded_file:
        text = extract_text_from_pdf(uploaded_file)

        st.subheader("📄 Extracted Text Preview")
        st.write(text[:500])

        if st.button("Analyze Resume"):

            if text.strip() == "":
                st.error("❌ PDF lo text ledu (image PDF kavachu)")
            else:
                analyze_resume(text)