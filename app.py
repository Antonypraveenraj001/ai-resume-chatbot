import gradio as gr
import os
from dotenv import load_dotenv
from openai import OpenAI
from resume_loader import load_resume
from prompt_template import build_prompt

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

resume_text = load_resume("data/resume.docx")

def chat_with_resume(message, history):
    prompt = build_prompt(resume_text, message)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful AI resume assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )

    return response.choices[0].message.content


interface = gr.ChatInterface(
    fn=chat_with_resume,
    title="AI Resume Assistant",
    description="Ask anything about my skills, experience, and career!"
)

if __name__ == "__main__":
    interface.launch()