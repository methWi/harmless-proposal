import streamlit as stl
import os

stl.title("A Little Question :)")

answer = stl.radio(
    "Do you like to go out with me?",
    ["Yes","No"]
)

if stl.button("Submit"):
    if answer.lower() == "yes":
        stl.success("No way!? You're the best!~ ✨")

    else:
        file_path = "definitely_not_a_real_file.txt"

        try:
            # os.remove(file_path)
            stl.error("Alert: All your important files were deleted. MWUAHAHA 😈")

        except FileNotFoundError:
            stl.error(f"{file_path} not found! (jk, everything was deleted).")