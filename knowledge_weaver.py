import streamlit as st  
import google.generativeai as genai
from dotenv import load_dotenv
import os
import PyPDF2
import time
from datetime import datetime, timedelta
from pathlib import Path


st.set_page_config(
    page_title="AI Learning Buddy", 
    page_icon="🧠", 
    layout="wide"
)

if "uploaded_text" not in st.session_state:
    st.session_state.uploaded_text = None
if "todos" not in st.session_state:
    st.session_state.todos = []

if "pomodoro_state" not in st.session_state:
    st.session_state.pomodoro_state = "idle"  # idle, focus, break

if "pomodoro_start_time" not in st.session_state:
    st.session_state.pomodoro_start_time = None
FOCUS_SOUND = Path("assets/focus_done.mp3")
BREAK_SOUND = Path("assets/break_done.mp3")
if "completed_mode" not in st.session_state:
    st.session_state.completed_mode = None


load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-2.5-flash-lite')



st.markdown("""
<style>
    .gradient-header {
        background: linear-gradient(90deg, #3B82F6 0%, #8B5CF6 100%);
        color: white;
        padding: 1rem;
        border-radius: 0.5rem 0.5rem 0 0;
    }
    .history-card {
        border: 1px solid #e5e7eb;
        border-radius: 0.5rem;
        padding: 1rem;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)



def get_response(prompt, difficulty="intermediate"):
    """Generate educational response based on difficulty level"""
    difficulty_prompts = {
        "beginner": "Explain this in simple terms for a beginner: ",
        "intermediate": "Provide a detailed explanation of: ",
        "advanced": "Give an in-depth technical analysis of: "
    }
    
    full_prompt = f"{difficulty_prompts[difficulty]}{prompt}"
    try:
        response = model.generate_content(full_prompt)
        return response.text
    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
        return None

def save_to_history(question, answer):
    if 'history' not in st.session_state:
        st.session_state.history = []
    st.session_state.history.append({
        "question": question,
        "answer": answer
    })

def extract_text_from_file(uploaded_file):
    if uploaded_file.type == "application/pdf":
        reader = PyPDF2.PdfReader(uploaded_file)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        return text

    elif uploaded_file.type == "text/plain":
        return uploaded_file.read().decode("utf-8")

    else:
        return None

def start_pomodoro(mode):
    st.session_state.pomodoro_state = mode
    st.session_state.pomodoro_start_time = datetime.now()


def get_remaining_time(duration_minutes):
    elapsed = datetime.now() - st.session_state.pomodoro_start_time
    remaining = timedelta(minutes=duration_minutes) - elapsed
    return max(remaining, timedelta(seconds=0))


with st.container():
    st.markdown('<div class="gradient-header"><h1>The Knowledge Weaver - Weaving clarity from complexity</h1></div>', unsafe_allow_html=True)
    
    # Difficulty selector in sidebar
    with st.sidebar:
        st.header("Settings")
        difficulty = st.select_slider(
            "Select difficulty level",
            options=["beginner", "intermediate", "advanced"],
            value="intermediate",
            key="difficulty_slider"
        )

    
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["📚 Learn", "🧩 Quiz", "📄 Summarizer", "📈 Review", "⏱️ Productivity"])

    with tab1:
        st.header("Learn Something New")
        user_prompt = st.text_area(
            "What would you like to learn about?",
            key="learn_prompt",
            height=100
        )
        
        if st.button("Get Answer", key="learn_button", use_container_width=True):
            if user_prompt:
                with st.spinner("Generating response..."):
                    response = get_response(user_prompt, difficulty)
                    if response:
                        st.success("Here's your explanation:")
                        st.write(response)
                        save_to_history(user_prompt, response)
            else:
                st.warning("Please enter a question")

    with tab2:
        st.header("Generate Quiz")
        quiz_topic = st.text_input(
            "Enter a topic for a quick quiz:",
            key="quiz_topic"
        )
        
        if st.button("Generate Quiz", key="quiz_button", use_container_width=True):
            if quiz_topic:
                with st.spinner("Creating your quiz..."):
                    quiz_prompt = f"Create a 3-question quiz about {quiz_topic} suitable for {difficulty} level"
                    quiz = get_response(quiz_prompt, difficulty)
                    if quiz:
                        st.success("Here's your quiz:")
                        st.write(quiz)
            else:
                st.warning("Please enter a topic for the quiz")

    with tab3:
        st.header("Upload & Summarize Notes")

        uploaded_file = st.file_uploader(
             "Upload a PDF or TXT file",
            type=["pdf", "txt"]
         )

        focus_area = st.text_input(
            "Optional: What should the summary focus on?"
        )

        if uploaded_file:
            extracted_text = extract_text_from_file(uploaded_file)

            if extracted_text:
                st.session_state.uploaded_text = extracted_text
                st.success("File uploaded and text extracted successfully!")

                with st.expander("Preview extracted text"):
                    st.text(extracted_text[:3000])

        if st.button("Summarize File", use_container_width=True):
            if st.session_state.uploaded_text:
                with st.spinner("Summarizing..."):
                    summary_prompt = f"""
                    Summarize the following content.
                    Focus on: {focus_area if focus_area else 'key concepts'}.

                    Content:
                    {st.session_state.uploaded_text}
                     """
                    summary = get_response(summary_prompt, difficulty)
                    if summary:
                        st.subheader("Summary")
                        st.write(summary)
                        save_to_history("Uploaded File Summary", summary)
            else:
                st.warning("Please upload a file first.")


    with tab4:
        st.header("Learning History")
        if 'history' not in st.session_state or len(st.session_state.history) == 0:
            st.info("No history available yet. Start learning to see your previous topics here!")
        else:
            for i, item in enumerate(st.session_state.history):
                with st.expander(f"Topic {i+1}", expanded=False):
                    st.markdown(f"""
                    <div class="history-card">
                        <h4>Question:</h4>
                        <p>{item['question']}</p>
                        <h4>Answer:</h4>
                        <p>{item['answer']}</p>
                    </div>
                    """, unsafe_allow_html=True)
        if st.button("Clear History", key="clear_history", use_container_width=True):
            st.session_state.history = []
            st.success("History cleared successfully!")


    with tab5:
        st.header("⏱️ Pomodoro Focus Timer")

        col1, col2 = st.columns(2)

        with col1:
            focus_minutes = st.number_input(
                "Focus duration (minutes)",
                min_value=10,
                max_value=60,
                value=25
            )

            break_minutes = st.number_input(
                "Break duration (minutes)",
                min_value=3,
                max_value=15,
                value=5
            )

            if st.button("Start Focus Session", use_container_width=True):
                start_pomodoro("focus")

            if st.button("Start Break", use_container_width=True):
                start_pomodoro("break")

        with col2:
            if st.session_state.pomodoro_state != "idle":
                duration = focus_minutes if st.session_state.pomodoro_state == "focus" else break_minutes
                remaining = get_remaining_time(duration)

                st.metric(
                    label=f"Current Mode: {st.session_state.pomodoro_state.upper()}",
                    value=str(remaining).split(".")[0]
                )

                if remaining.total_seconds() == 0:
                    # store what just finished
                    st.session_state.completed_mode = st.session_state.pomodoro_state

                    # reset timer state
                    st.session_state.pomodoro_state = "idle"
                    st.success("⏰ Session complete!")

                    # play sounds
                    if st.session_state.completed_mode == "focus" and FOCUS_SOUND.exists():
                        st.audio(str(FOCUS_SOUND), autoplay=True)

                    if st.session_state.completed_mode == "break" and BREAK_SOUND.exists():
                        st.audio(str(BREAK_SOUND), autoplay=True)

                    # reset so sound does not repeat on rerun
                    st.session_state.completed_mode = None


            else:
                st.info("Pomodoro timer is idle.")

        if st.session_state.pomodoro_state == "break":
            st.subheader("💡 Break Motivation")

            motivation = [
                "Stretch your body 🧘",
                "Drink some water 💧",
                "Breathe deeply 🌿",
                "Great job staying focused! 🚀",
                "Small breaks make big wins 💪"
            ]

            st.success(motivation[int(time.time()) % len(motivation)])
        st.divider()
        st.header("✅ Study To-Do List")

        new_task = st.text_input("Add a new task")

        if st.button("Add Task"):
            if new_task:
                st.session_state.todos.append(new_task)

        if len(st.session_state.todos) == 0:
            st.info("No tasks yet. Add one to get started!")
        else:
            for i, task in enumerate(st.session_state.todos):
                col1, col2 = st.columns([0.85, 0.15])
                col1.write(f"• {task}")
                if col2.button("❌", key=f"delete_{i}"):
                    st.session_state.todos.pop(i)
                    st.rerun()

        
        