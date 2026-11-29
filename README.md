# Harmless Proposal ✨
*README last updated on: 29/11/2026.*

## Preview
<br>


https://github.com/user-attachments/assets/8c206275-d89b-4647-acda-2015ecbf6951



## About App
Original implementation link (Instagram → @pycode.hubb): https://www.instagram.com/p/DgP9UxzjQc8/?hvrq=Y3B4ejQ5ZmticXlp
<br>

I saw on Instagram, a Python script that would delete some of the user's files if they said no. I thought it was funny & at that time, I wondered whether that script actually worked (I couldn't find out though..). It looked something like this (I switched up some prompts) : 
<br>

<img width="709" height="353" alt="image" src="https://github.com/user-attachments/assets/7765a5bf-acf3-41c6-813d-f8573c4d74af" />


I just added a file path that didn't exist, so nothing really happens to the user's files.

So I thought, why not make my own implementation with Streamlit so I get to practice making a web app alongside some Python as well. Also, this was my first time trying Streamlit.

The code consists of:
- Radio buttons.
- Some file handling.
- If-else conditions.
- Try-except to handle errors.

I actually bypassed the error by commenting out the line that would remove a file, since the file doesn't exist anyway. 

In essence, this was a fun little coding project to build, that doesn't do much but was a good way to practice a little Python and explore a new framework. 
## Repository Contents
**harmless_proposal.py →** Streamlit application (Runs on web browser)
<br>
**harmless_proposal_og.py →** Terminal version (Runs on the terminal)
<br>
**.gitignore →** Files that are not pushed to GitHub.
<br>
**requirements.txt →** Dependencies that're needed to run the project.

## What I used to build this and any future implementations.
**Tech stack:** Python, Streamlit
<br>
**Other tools I used:** Git, GitHub, ChatGPT
<br>
**Future Implementations:**
- Probably add a form to input time, location and some notes.

## How to run this app locally.
1. Clone the repository (or copy the code into a Python file)
  
2. Install dependencies (Streamlit) which is mentioned in `requirements.txt` using `pip install -r requirements.txt`. Using `pip install streamlit` will just install Streamlit.  

4. Run the application:
`streamlit run harmless_proposal.py`
