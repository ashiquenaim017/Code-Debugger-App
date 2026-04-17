import streamlit as st
import os,io
from dotenv import load_dotenv
from google import genai

load_dotenv()

my_api_key=os.getenv("GOOGLE_GEMINI_API")
client = genai.Client(api_key=my_api_key)
def issue_generator(images,selected_op):
    prompt=f"Please give me only {selected_op} for this code images with detail explanation and easily understandable way.Make sure the text will be marked down"
    response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents=[images,prompt],
     )

    return response.text
