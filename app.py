import streamlit as st
from api_calling import note_generator,audio_transcription,quiz_generator
from PIL import Image

#title
st.title("Note Summary and Quiz Generator")
st.markdown("Upload 3 images to generate Note summary")
st.divider()

#sidebar
with st.sidebar:
    st.header("Controls")
    images = st.file_uploader("Upload the photos of your note",
                              type=['jpg','jpeg','png'], 
                              accept_multiple_files=True)

    pil_images = []

    for img in images:
        pil_img = Image.open(img)
        pil_images.append(pil_img)

    if images:
        if len(images)>3:
            st.error("upload at max 3 images")
        else:
            st.subheader("upload the photos")

            col = st.columns(len(images))            

            for i,img in enumerate(images):
                with col[i] : 
                    st.image(img)

    #difficulty
    selected_option = st.selectbox("Enter the difficulty in your quiz",
                 ("Easy","Medium","Hard"),
                 index=None
                 )
    if(selected_option):
        st.markdown(f"You selected **{selected_option}** as difficulty level")        

    pressed = st.button("Click the button to initiate AI", 
                        type="primary")
    
if pressed:
    if not images:
        st.error("You must upload 1 image")
    if not selected_option:
        st.error("You must select a diffuculty")

    if images and selected_option:
        #note
        with st.container(border=True):
            st.subheader("Your Note")

            with st.spinner("AI is writing for you"):
                generated_note = note_generator(pil_images) 
                st.markdown(generated_note)
        
        #audio transcript
        with st.container(border=True):
            st.subheader("Audio Transcription")
            with st.spinner("Audio transcripting..."):                
                audio_transcript = audio_transcription(generated_note)
                st.audio(audio_transcript)
        
        #quiz
        with st.container(border=True):
            st.subheader(f"Quiz ({selected_option}) diffculty")
            with st.spinner("Generating quizes"):
                quizz = quiz_generator(pil_images, selected_option)
                st.markdown(quizz)
