
import streamlit as st

from analyzer import (
    extract_resume_text,
    compare_resume,
    generate_suggestions,
    create_report
)


st.set_page_config(
    page_title="AI Resume Match Analyzer",
    page_icon="📄",
    layout="wide"
)


def main():

    st.title("📄 AI Resume & Job Match Analyzer")

    st.caption(
        "Analyze resume relevance, identify missing skills, "
        "and improve your job application."
    )

    st.info(
        "Your uploaded document is processed during this session. "
        "This application does not intentionally save uploaded resumes."
    )

    st.divider()

    st.subheader("1. Upload Your Resume")

    resume_file = st.file_uploader(
        "Upload PDF or DOCX",
        type=["pdf", "docx"]
    )

    st.subheader("2. Enter Job Description")

    job_text = st.text_area(
        "Paste the complete job description",
        height=220,
        placeholder="Paste the job requirements here..."
    )

    if st.button(
        "Analyze Resume",
        type="primary",
        use_container_width=True
    ):

        if resume_file is None:
            st.error("Please upload your resume.")
            return

        if not job_text.strip():
            st.error("Please enter a job description.")
            return

        try:
            with st.spinner("Analyzing your resume..."):

                resume_text = extract_resume_text(resume_file)

                if not resume_text.strip():
                    st.error(
                        "No readable text found. "
                        "The PDF may be scanned or image-based."
                    )
                    return

                result = compare_resume(
                    resume_text,
                    job_text
                )

                suggestions = generate_suggestions(result)

            st.session_state["analysis"] = result
            st.session_state["suggestions"] = suggestions

        except Exception as error:
            st.error(f"Analysis failed: {error}")
            return

    result = st.session_state.get("analysis")

    if result is None:
        st.caption(
            "Upload a resume and provide a job description "
            "to begin."
        )
        return

    st.divider()

    st.subheader("3. Analysis Results")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Text Similarity",
        f"{result['similarity']}%"
    )

    col2.metric(
        "Skill Coverage",
        f"{result['skill_coverage']}%"
    )

    col3.metric(
        "Matched Skills",
        len(result["matched_skills"])
    )

    st.caption(
        "Text similarity is a TF-IDF cosine similarity score, "
        "not an official ATS score or hiring probability."
    )

    st.progress(
        result["similarity"] / 100
    )

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("✅ Matched Skills")

        if result["matched_skills"]:
            for skill in result["matched_skills"]:
                st.success(skill)
        else:
            st.info("No matching known skills detected.")

    with right:
        st.subheader("⚠️ Missing Skills")

        if result["missing_skills"]:
            for skill in result["missing_skills"]:
                st.warning(skill)
        else:
            st.success("No missing known skills detected.")

    st.divider()

    st.subheader("📚 Skills Found in Resume")

    st.write(
        ", ".join(result["resume_skills"])
        if result["resume_skills"]
        else "No known skills detected."
    )

    st.subheader("💡 Improvement Suggestions")

    for suggestion in st.session_state["suggestions"]:
        st.markdown(f"- {suggestion}")

    st.divider()

    st.subheader("📊 Document Statistics")

    col1, col2 = st.columns(2)

    col1.metric(
        "Resume Word Count",
        result["resume_word_count"]
    )

    col2.metric(
        "Job Description Word Count",
        result["job_word_count"]
    )

    report = create_report(result)

    st.download_button(
        "📥 Download Skill Analysis CSV",
        data=report.to_csv(index=False).encode("utf-8"),
        file_name="resume_match_report.csv",
        mime="text/csv",
        use_container_width=True
    )


if __name__ == "__main__":
    main()
