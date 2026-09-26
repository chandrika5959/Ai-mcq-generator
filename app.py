import json

import pandas as pd
import streamlit as st

from file_processor import extract_text
from mcq_generator import generate_mcqs


st.set_page_config(
    page_title="AI MCQ Generator",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 AI-Powered MCQ Generator")

st.write(
    "Upload study material and generate multiple-choice questions "
    "using Generative AI."
)


# --------------------------------------------------
# Sidebar configuration
# --------------------------------------------------

st.sidebar.header("Quiz Configuration")

subject = st.sidebar.text_input(
    "Subject",
    value="Computer Science"
)

difficulty = st.sidebar.selectbox(
    "Difficulty",
    ["Easy", "Medium", "Hard"]
)

number = st.sidebar.number_input(
    "Number of questions",
    min_value=1,
    max_value=20,
    value=5,
    step=1
)


# --------------------------------------------------
# File upload
# --------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload your study material",
    type=["pdf", "txt"]
)


if uploaded_file is not None:

    st.success(
        f"Uploaded: {uploaded_file.name}"
    )

    try:

        text = extract_text(uploaded_file)

        if not text:

            st.error(
                "No readable text was found. "
                "Try a text-based PDF or TXT file."
            )

        else:

            st.caption(
                f"Extracted approximately {len(text):,} characters."
            )

            with st.expander("Preview extracted text"):

                st.text(
                    text[:5000]
                )

            if st.button(
                "Generate MCQs",
                type="primary"
            ):

                try:

                    with st.spinner(
                        "Generating questions..."
                    ):

                        result = generate_mcqs(
                            text=text,
                            number=int(number),
                            subject=subject,
                            difficulty=difficulty
                        )

                    st.session_state["mcq_result"] = result

                    st.success(
                        "MCQs generated successfully!"
                    )

                except Exception as error:

                    st.error(
                        "Question generation failed."
                    )

                    st.exception(error)

    except Exception as error:

        st.error(
            "Could not process the uploaded file."
        )

        st.exception(error)


# --------------------------------------------------
# Display generated MCQs
# --------------------------------------------------

result = st.session_state.get(
    "mcq_result"
)


if result is not None:

    st.divider()

    st.header(
        "Generated Questions"
    )

    rows = []

    for index, mcq in enumerate(
        result.questions,
        start=1
    ):

        st.subheader(
            f"Question {index}"
        )

        st.write(
            mcq.question
        )

        st.write(
            f"A. {mcq.option_a}"
        )

        st.write(
            f"B. {mcq.option_b}"
        )

        st.write(
            f"C. {mcq.option_c}"
        )

        st.write(
            f"D. {mcq.option_d}"
        )

        with st.expander(
            "Show answer and explanation"
        ):

            st.write(
                f"**Correct answer:** {mcq.answer}"
            )

            st.write(
                f"**Explanation:** {mcq.explanation}"
            )

        rows.append(
            {
                "Question": mcq.question,
                "Option A": mcq.option_a,
                "Option B": mcq.option_b,
                "Option C": mcq.option_c,
                "Option D": mcq.option_d,
                "Answer": mcq.answer,
                "Explanation": mcq.explanation
            }
        )


    # --------------------------------------------------
    # Download MCQs
    # --------------------------------------------------

    if rows:

        df = pd.DataFrame(rows)

        st.subheader(
            "Download Questions"
        )

        csv_data = df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="Download as CSV",
            data=csv_data,
            file_name="generated_mcqs.csv",
            mime="text/csv"
        )

        json_data = json.dumps(
            result.model_dump(),
            indent=2,
            ensure_ascii=False
        )

        st.download_button(
            label="Download as JSON",
            data=json_data,
            file_name="generated_mcqs.json",
            mime="application/json"
        )