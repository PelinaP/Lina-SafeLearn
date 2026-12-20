import streamlit as st
import re

st.set_page_config(
    page_title="Lina SafeLearn",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ Lina SafeLearn")
st.subheader("Privacy-Preserving AI and Child Data Protection")

st.caption("Developed by Lina Technologies, Zambia")

st.warning(
    "Early-stage prototype. Use synthetic data only. "
    "Do not upload real student records."
)

PATTERNS = {
    "Email address": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
    "Phone number": r"(?<!\w)(?:\+260|0)[\s-]?[79]\d(?:[\s-]?\d){7}(?!\d)",
    "National registration number": r"\b\d{6}/\d{2}/\d\b",
    "Date of birth": r"\b\d{1,2}[/-]\d{1,2}[/-]\d{4}\b"
}

sample_text = """Student Record - Synthetic Example

Student Name: Jane Example
Date of Birth: 12/05/2012
Parent Email: parent@example.com
Contact Number: +260971234567
Registration Number: 123456/78/1
Class: Grade 7
"""

st.sidebar.header("About SafeLearn")
st.sidebar.write(
    "An open-source initiative supporting safer "
    "digital transformation in education."
)

st.sidebar.info("Prototype v0.1 | Rule-based detection")

uploaded_file = st.file_uploader(
    "Upload a synthetic text document",
    type=["txt"]
)

if uploaded_file is not None:
    sample_text = uploaded_file.getvalue().decode(
        "utf-8", errors="replace"
    )

document = st.text_area(
    "Document to analyze",
    value=sample_text,
    height=280
)

if st.button("Analyze and Redact", type="primary"):
    findings = []
    redacted_text = document

    for category, pattern in PATTERNS.items():
        matches = re.findall(pattern, document)

        for match in matches:
            findings.append({
                "Category": category,
                "Detected information": match
            })

        redacted_text = re.sub(
            pattern,
            f"[REDACTED: {category}]",
            redacted_text
        )

    st.metric("Sensitive items detected", len(findings))

    if findings:
        st.subheader("Detection results")
        st.dataframe(findings, use_container_width=True)
    else:
        st.info("No supported sensitive data patterns detected.")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Original document")
        st.text(document)

    with col2:
        st.subheader("Redacted document")
        st.text(redacted_text)

    st.download_button(
        label="Download redacted document",
        data=redacted_text,
        file_name="redacted_document.txt",
        mime="text/plain"
    )

    st.warning(
        "Review the output manually. This prototype "
        "does not detect every type of personal information."
    )

st.divider()
st.caption("Lina Technologies | Securing Africa's Digital Future")
