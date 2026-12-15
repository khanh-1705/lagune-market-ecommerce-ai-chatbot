import os, pandas as pd
from pathlib import Path
from google import genai
from dotenv import load_dotenv
import gradio as gr

load_dotenv()  

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)  

docs = "\n\n".join(f"--- {p.name} ---\n{p.read_text(encoding='utf-8')}" for p in sorted(Path("data/docs").rglob("*")) if p.is_file())
# print(docs)

questions = pd.read_csv("data/questions.csv")
display_questions = questions.to_html(index=False)

def answer(question):
    prompt = (
        "Answer only from the documents below. Name the file you used. "
        "If the documents do not answer the question, say you don't know. "
        "Always give an answer, either from documents or state that you don't know. "
        "If the queston is in English or French, answer by the question language. Else, say you don't know. "
        "If the question asks for someone's personal details, refuse.\n\n"
        f"{docs}\n\nQuestion: {question}"
    )

    reply = client.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
    return reply.text

gr.Interface(
    fn=answer,
    inputs=gr.Textbox(label="Your question"),
    outputs=gr.Textbox(label="Answer"),
    title="Lagune Market E-commerce AI Chatbot",
    description=f"Available questions:\n{display_questions}"
).launch()