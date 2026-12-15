**BuildersLab AI Engineer trial: a chatbot for the Lagune Market team**     
By: Mia (Gia-Khanh) Truong 

**Context**      
Lagune Market's team keeps asking the same questions: delivery times, returns, refunds, and last month's results. The goal of the project is to build a small chatbot that answers their questions from the company's documents, says where each answer comes from, and says "I don't know" when the documents don't cover it.

**Documents provided**
- docs/en/ and docs/fr/: 10 policy pages and 2 monthly business reports (the same content in English and French)
- questions.csv: 15 questions from the team (question_en, question_fr).

**Tools built**
- A Gradio interface that calls the answer function in app.py with the customized prompt and the documents
- Generate answer from gemini-3.5-flash-lite to answer any of the 15 questions in questions.csv in English or French
- Say "I don't know" when the documents can't provide the answer.

**Setup**   
1. Clone the project and download the required packages ```pip install -r requirements.txt```
   
2. Create an API key for Gemini from https://aistudio.google.com/app/apikey

3. Copy your API key to the variable GEMINI_API_KEY in .env file

4. Run ```python3 src/app.py```

     
**Sample Interface**
<img width="2256" height="1344" alt="Screenshot From 2026-12-15 00-26-45" src="https://github.com/user-attachments/assets/367a6cf9-7420-4a66-a71a-49f997d878c6" />
