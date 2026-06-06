import streamlit as st
import requests

SERVER_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Document Q&A", layout="wide")

st.title("📄 Multi File Upload & Question Answering")

# Upload files
uploaded_files = st.file_uploader(
    "Upload Files",
    type=["pdf", "docx", "txt", "jpg", "jpeg", "png"],
    accept_multiple_files=True
)

# Upload button
if st.button("Upload Files"):

    if not uploaded_files:
        st.warning("Please upload at least one file.")
    else:

        files = []

        for file in uploaded_files:
            files.append(
                (
                    "files",
                    (
                        file.name,
                        file.getvalue(),
                        file.type
                    )
                )
            )

        try:
            response = requests.post(
                f"{SERVER_URL}/uploads",
                files=files
            )

            if response.status_code == 200:
                st.success("Files uploaded successfully")
                st.json(response.json())
            else:
                st.error(
                    f"Upload Failed ({response.status_code})"
                )
                st.text(response.text)

        except Exception as e:
            st.error(str(e))


st.divider()

st.subheader("❓ Ask Questions")

question = st.text_area(
    "Enter your question",
    height=100,
    placeholder="Ask anything from uploaded files..."
)

if st.button("Get Answer"):

    if question.strip() == "":
        st.warning("Please enter a question.")
    else:

        try:
            response = requests.post(
                f"{SERVER_URL}/query",
                json={
                    "question": question
                }
            )

            if response.status_code == 200:

                data = response.json()

                st.success("Answer Generated")

                st.write("### Answer")
                st.write(data.get("answer"))

            else:
                st.error(
                    f"Error ({response.status_code})"
                )
                st.text(response.text)

        except Exception as e:
            st.error(str(e))


st.divider()

st.subheader("📝 Multiple Questions")

questions = st.text_area(
    "Enter multiple questions (one per line)",
    height=150
)

if st.button("Ask All Questions"):

    q_list = [
        q.strip()
        for q in questions.split("\n")
        if q.strip()
    ]

    if not q_list:
        st.warning("Enter at least one question.")
    else:

        for idx, q in enumerate(q_list, start=1):

            try:
                response = requests.post(
                    f"{SERVER_URL}/query",
                    json={
                        "question": q
                    }
                )

                st.write(f"### Question {idx}")
                st.write(q)

                if response.status_code == 200:
                    st.success(
                        response.json().get("answer")
                    )
                else:
                    st.error(response.text)

            except Exception as e:
                st.error(str(e))