🧠 The Knowledge Weaver
Weaving clarity from complexity

The Knowledge Weaver is an AI-powered study companion built with Streamlit and Google Gemini.
It helps learners understand concepts, generate quizzes, summarize study materials, and stay productive using an integrated Pomodoro timer and task manager.

🚀 Features

📚 Learn Mode

   Ask questions on any topic
   Choose difficulty level:
      Beginner
      Intermediate
      Advanced
   AI-generated explanations tailored to your level

🧩 Quiz Generator

   Instantly generate short quizzes on any topic

   Difficulty-aware quiz generation

   Ideal for quick self-assessment

📄 Notes Summarizer

   Upload PDF or TXT files

   Extracts and summarizes content using AI

   Optional focus area for targeted summaries

   Preview extracted text before summarizing

📈 Learning History

   Automatically saves:

   Questions asked

   AI-generated answers

   Review past learning sessions

   Clear history anytime

⏱️ Productivity Suite

   Pomodoro Focus Timer

   Custom focus & break durations

   Audio alerts when sessions complete

   Study To-Do List

   Add and delete tasks

   Simple and distraction-free

🛠️ Tech Stack

Frontend / App Framework: Streamlit

AI Model: Google Gemini (gemini-2.5-flash-lite)

Environment Management: python-dotenv

PDF Processing: PyPDF2

Language: Python 3.9+

📂 Project Structure
The-Knowledge-Weaver/
│
├── assets/
│   ├── focus_done.mp3
│   └── break_done.mp3
│
├── .gitignore
├── knowledge_weaver.py
├── requirements.txt
└── README.md

🔑 Environment Setup
1️⃣ Clone the Repository
git clone https://github.com/meghaaun/The-Knowledge-Weaver.git
cd The-Knowledge-Weaver

2️⃣ Create a Virtual Environment (Recommended)
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Set Up Environment Variables

Create a .env file in the project root:

GEMINI_API_KEY=your_api_key_here


🔐 Never commit your API key to GitHub.

▶️ Running the App
streamlit run knowledge_weaver.py


The app will open in your browser automatically.

🎯 Usage Tips

Use Advanced mode for technical or exam-oriented topics

Upload shorter PDFs or focused notes for better summaries

Combine Pomodoro + To-Do List for distraction-free study sessions

Clear history periodically to keep the app lightweight

⚠️ Known Limitations

Very large PDFs may exceed model token limits

Quiz answers are not auto-graded (yet)

Internet connection required for AI features

🛣️ Future Enhancements

Interactive quiz scoring and answer validation.

Topic-wise performance tracking and learning analytics.

Adaptive learning recommendations based on student performance.

MCQ-based assessments with conceptual, application-based, numerical, case-based and data-interpretation questions.

On-screen calculator and Excel-compatible spreadsheet workspace.

Chunked summarization for large documents.

Export summaries as PDF.

User authentication and persistent storage.

Interactive learning analytics dashboard.

Dark mode UI.

🤝 Contributing

Contributions are welcome!
Feel free to fork the repository, open issues, or submit pull requests.

📜 License

This project is for educational and personal use.
Please review Google Gemini’s usage policies before deploying commercially.

🙌 Acknowledgements

I would like to express my sincere gratitude to the **EduTech Team** for their mentoring, guidance, and continuous support during the development of *The Knowledge Weaver*. Their insights and encouragement played a significant role in shaping this project.

Additional thanks to:
- Streamlit Community  
- Google Gemini API
- PyPDF2 contributors 
- Open-source Python ecosystem
