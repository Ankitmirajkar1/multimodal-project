import streamlit as st
import uuid

from utils.openai_utils import analyze_image
from utils.pdf_utils import pdf_to_images
from utils.ocr_utils import extract_text
from utils.audio_utils import generate_audio

st.set_page_config(page_title="Multimodal Tutor Agent", page_icon=":mortar_board:")

st.title("Multimodal Tutor Agent")

st.write("Upload an image of handwritten notes, diagrams, charts, code screenshots, or PDFs to get a detailed analysis, summary notes, questions, important concepts, and a mind map.")

uploaded_file = st.file_uploader("Choose an image or PDF file", type=["jpg", "jpeg", "png", "pdf"])

if uploaded_file:

    file_extensions = uploaded_file.name.split(".")[-1].lower() ## Extract the file extension from the uploaded file name and convert it to lowercase for consistency

    file_path = f"uploads/{uuid.uuid4()}.{file_extensions}"

    with open(file_path, "wb") as f:
        f.write(uploaded_file.read())

    st.success("File uploaded successfully!")

    image_paths = []

    if file_extensions == "pdf":
        image_paths = pdf_to_images(file_path)
    else:
        image_paths.append(file_path)

    file_response= ""

    with st.spinner("Analyzing the content..."):

        for image_path in image_paths:
            response = analyze_image(image_path)

            file_response += f"Analysis for {uploaded_file.name}:\n\n"
            file_response += response + "\n\n"

    st.subheader("Analysis Result")
    st.write(file_response)
    st.subheader("Audio Explanation")
    with st.spinner("Generating audio explanation..."):
        audio_file = generate_audio(file_response[:2000])

    audio_bytes = open(audio_file, "rb").read()

    st.audio(audio_bytes, format="audio/mp3")