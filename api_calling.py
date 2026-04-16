from google import genai
from dotenv import load_dotenv
import os 
from gtts import gTTS
import streamlit as st
import io


#loading the environment variable
load_dotenv()

my_api_key = os.getenv("GEMINI_API_KEY")

#initializing a client
client = genai.Client(api_key=my_api_key)

#note generator
#contents a list jay
def note_generator(images):
    prompt = """Summarize the picture in note format a max 100 words keep in mind generate notes based on the language used in image, 
                make sure to add necessary markdown to 
                differeniate different secion"""
    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents = [images,prompt]
    )

    return response.text

def audio_transcription(text):
    speech = gTTS(text, lang='bn', slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)

    return audio_buffer

def quiz_generator(image, difficulty):
    prompt = f"generate 3quizes based on the {difficulty}. make sure to add markdown"

    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents=[image, prompt]
    )

    return response.text