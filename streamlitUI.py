import streamlit as st
from main.extract_data import chain



st.set_page_config(page_title="Job Info Extractor", layout="centered")

st.title("Job Information Extractor")
st.write("Paste an article or job description and extract structured job details.")

article_text = st.text_area(
    "Article / Job Description Text",
    height=250,
    placeholder="Paste the article text here..."
)

if st.button("Extract Job Details"):
    if not article_text.strip():
        st.warning("Please paste some text first.")
    else:
        with st.spinner("Extracting information..."):
            try:
                result = chain.invoke({"text": article_text})

                st.success("Extraction complete")

                st.subheader("Job Name")
                st.write(result.job_name)

                st.subheader("Years of Experience")
                st.write(result.years_of_experience)

                st.subheader("Responsibilities")
                for r in result.responsibilities:
                    st.write(f"- {r}")

            except Exception as e:
                st.error("Failed to parse the response.")
                st.code(str(e))