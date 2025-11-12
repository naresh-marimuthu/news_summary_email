import streamlit as st
from pathlib import Path
import news

st.title("My News APP")

news.image_downloader("https://thumbs.dreamstime.com/b/news-woodn-dice-depicting-letters-bundle-small-newspapers-leaning-left-dice-34802664.jpg")

file_path = Path("Image.jpg")

if file_path.exists():
    st.image("Image.jpg")
else:
    print("Image not exist")

title, description = news.read_to_web("tesla")

for i in range(len(title)):
    st.write(f"<b>{title[i]}</b> \n")
    st.write(f"{description[i]} \n")