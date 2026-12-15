BuildersLab AI Engineer trial: a chatbot for the Lagune Market team    
By: Mia (Gia-Khanh) Truong 

Lagune Market's team keeps asking the same questions: delivery times, returns, refunds, and last month's results. The goal of the project is to build a small chatbot that answers their questions from the company's documents, says where each answer comes from, and says "I don't know" when the documents don't cover it.

**Files**
- docs/en/ and docs/fr/: 10 policy pages and 2 monthly business reports (the same content in English and French)
- questions.csv: 15 questions from the team (question_en, question_fr).

**Setup**   
1. Download the required packages
```
pip install -r requirements.txt
```

python3 src/main.py