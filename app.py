import streamlit as st
import pandas as pd
from ml_model import predict_topic

from database.db import (
    create_tables,
    add_student,
    save_quiz_result,
    get_student_progress
)

st.set_page_config(
    page_title="Knowledge Map AI",
    page_icon="🎓",
    layout="wide"
)

create_tables()

# CSS DESIGN
st.markdown("""
<style>
.topic-card {
    padding: 15px;
    border-radius: 10px;
    margin: 8px 0;
    border: 1px solid #999999;
}

.strong-card {
    background-color: #d8f3dc;
    color: #14532d;
}

.weak-card {
    background-color: #ffe5e5;
    color: #991b1b;
}

.topic-name {
    font-size: 20px;
    font-weight: bold;
    color: #111111;
}

.topic-status {
    font-size: 16px;
    font-weight: bold;
}
.topic-status {
    font-size: 15px;
}
</style>
""", unsafe_allow_html=True)


# SIDEBAR MENU
st.sidebar.title("Knowledge Map AI")

page = st.sidebar.radio(
    "Main Menu",
    [
        "Dashboard",
        "Student Registration",
        "Take a Quiz",
        "Final Practice Test",
        "My Progress",
        "Recommendations",
        "Knowledge Gap Analysis",
        "Learning Resources"
    ]
)


# QUIZ QUESTIONS
questions = [

 # VARIABLES
    {"topic": "Variables", "level": "Beginner", "question": "Which symbol is used to assign a value in Python?", "options": ["=", "==", "+", "*"], "answer": "="},
    {"topic": "Variables", "level": "Beginner", "question": "Which is a valid variable name?", "options": ["2name", "my_name", "my-name", "class"], "answer": "my_name"},
    {"topic": "Variables", "level": "Beginner", "question": "What is the value of x after x = 10?", "options": ["5", "10", "0", "None"], "answer": "10"},
    {"topic": "Variables", "level": "Beginner", "question": "Which function displays a variable's value?", "options": ["input()", "print()", "type()", "len()"], "answer": "print()"},
    {"topic": "Variables", "level": "Intermediate", "question": "What is the output of x = 5; x = x + 2; print(x)?", "options": ["5", "2", "7", "10"], "answer": "7"},
    {"topic": "Variables", "level": "Intermediate", "question": "Which assignment gives the same result as x = x + 3?", "options": ["x -= 3", "x *= 3", "x += 3", "x /= 3"], "answer": "x += 3"},
    {"topic": "Variables", "level": "Intermediate", "question": "What is the type of x in x = 3.5?", "options": ["int", "str", "float", "bool"], "answer": "float"},
    {"topic": "Variables", "level": "Advanced", "question": "What is the output of a = 5; b = a; a = 8; print(b)?", "options": ["5", "8", "13", "Error"], "answer": "5"},
    {"topic": "Variables", "level": "Advanced", "question": "Which statement swaps a and b in one line?", "options": ["a = b", "a, b = b, a", "a == b", "swap(a,b)"], "answer": "a, b = b, a"},
    {"topic": "Variables", "level": "Advanced", "question": "What is the output of x = 10; x *= 2; print(x)?", "options": ["10", "12", "20", "22"], "answer": "20"},
# DATA TYPES
    {"topic": "Data Types", "level": "Beginner", "question": "Which data type stores whole numbers?", "options": ["int", "str", "float", "bool"], "answer": "int"},
    {"topic": "Data Types", "level": "Beginner", "question": "Which data type stores text?", "options": ["int", "str", "float", "bool"], "answer": "str"},
    {"topic": "Data Types", "level": "Beginner", "question": "What is the data type of 3.14?", "options": ["int", "str", "float", "bool"], "answer": "float"},
    {"topic": "Data Types", "level": "Beginner", "question": "Which value represents True or False?", "options": ["int", "list", "bool", "str"], "answer": "bool"},
    {"topic": "Data Types", "level": "Intermediate", "question": "What is int('25')?", "options": ["'25'", "25", "25.0", "Error"], "answer": "25"},
    {"topic": "Data Types", "level": "Intermediate", "question": "What is type([1, 2, 3])?", "options": ["tuple", "dict", "list", "set"], "answer": "list"},
    {"topic": "Data Types", "level": "Intermediate", "question": "Which data type stores key-value pairs?", "options": ["list", "tuple", "dict", "set"], "answer": "dict"},
    {"topic": "Data Types", "level": "Advanced", "question": "What is bool(0)?", "options": ["True", "False", "0", "Error"], "answer": "False"},
    {"topic": "Data Types", "level": "Advanced", "question": "Which data type cannot be changed after creation?", "options": ["list", "dict", "set", "tuple"], "answer": "tuple"},
    {"topic": "Data Types", "level": "Advanced", "question": "What is the result of type(10).__name__?", "options": ["int", "float", "str", "number"], "answer": "int"}, 
    # LOOPS
    {"topic": "Loops", "level": "Beginner", "question": "Which keyword starts a for loop?", "options": ["if", "for", "def", "class"], "answer": "for"},
    {"topic": "Loops", "level": "Beginner", "question": "Which keyword starts a while loop?", "options": ["while", "repeat", "loop", "when"], "answer": "while"},
    {"topic": "Loops", "level": "Beginner", "question": "What does range(3) produce?", "options": ["0, 1, 2", "1, 2, 3", "0, 1, 2, 3", "3"], "answer": "0, 1, 2"},
    {"topic": "Loops", "level": "Beginner", "question": "Which statement stops a loop?", "options": ["skip", "stop", "break", "exit"], "answer": "break"},
    {"topic": "Loops", "level": "Intermediate", "question": "How many times does for i in range(5) run?", "options": ["4", "5", "6", "Infinite"], "answer": "5"},
    {"topic": "Loops", "level": "Intermediate", "question": "What does continue do?", "options": ["Stops the loop", "Skips to the next iteration", "Restarts the program", "Ends Python"], "answer": "Skips to the next iteration"},
    {"topic": "Loops", "level": "Intermediate", "question": "What is the output of for i in range(2): print(i)?", "options": ["1 2", "0 1", "0 1 2", "2"], "answer": "0 1"},
    {"topic": "Loops", "level": "Advanced", "question": "How many times does the inner loop run in for i in range(3): for j in range(2)?", "options": ["2", "3", "5", "6"], "answer": "6"},
    {"topic": "Loops", "level": "Advanced", "question": "What does break do in a nested loop?", "options": ["Stops all loops", "Stops only the nearest enclosing loop", "Skips all loops", "Restarts the outer loop"], "answer": "Stops only the nearest enclosing loop"},
    {"topic": "Loops", "level": "Advanced", "question": "What is the output of sum(range(1, 4))?", "options": ["3", "6", "10", "4"], "answer": "6"},
    # FUNCTIONS
    {"topic": "Functions", "level": "Beginner", "question": "Which keyword is used to define a function in Python?", "options": ["function", "def", "fun", "define"], "answer": "def"},
    {"topic": "Functions", "level": "Beginner", "question": "How do you call a function named greet?", "options": ["call greet", "greet()", "def greet", "run greet"], "answer": "greet()"},
    {"topic": "Functions", "level": "Beginner", "question": "Which keyword sends a value back from a function?", "options": ["print", "break", "return", "send"], "answer": "return"},
    {"topic": "Functions", "level": "Beginner", "question": "What does a function help us do?", "options": ["Reuse code", "Delete Python", "Stop the computer", "Create folders"], "answer": "Reuse code"},
    {"topic": "Functions", "level": "Intermediate", "question": "What is a parameter?", "options": ["A value returned by a function", "A variable listed in a function definition", "A loop", "A comment"], "answer": "A variable listed in a function definition"},
    {"topic": "Functions", "level": "Intermediate", "question": "What is the output of def add(a, b): return a + b; print(add(2, 3))?", "options": ["2", "3", "5", "23"], "answer": "5"},
    {"topic": "Functions", "level": "Intermediate", "question": "What is a default argument?", "options": ["An argument with a preset value", "A required loop", "A variable outside Python", "A return statement"], "answer": "An argument with a preset value"},
    {"topic": "Functions", "level": "Advanced", "question": "What does a function return if there is no return statement?", "options": ["0", "False", "None", "An error"], "answer": "None"},
    {"topic": "Functions", "level": "Advanced", "question": "What is a lambda function?", "options": ["An anonymous small function", "A type of loop", "A class", "A module"], "answer": "An anonymous small function"},
    {"topic": "Functions", "level": "Advanced", "question": "What is recursion?", "options": ["A function calling itself", "A loop without a condition", "A list operation", "A data type"], "answer": "A function calling itself"},
    # LISTS
    {"topic": "Lists", "level": "Beginner", "question": "Which brackets are used to create a Python list?", "options": ["()", "{}", "[]", "<>"], "answer": "[]"},
    {"topic": "Lists", "level": "Beginner", "question": "Can a Python list store multiple values?", "options": ["Yes", "No", "Only one", "None"], "answer": "Yes"},
    {"topic": "Lists", "level": "Beginner", "question": "What is the index of the first list element?", "options": ["0", "1", "-1", "2"], "answer": "0"},
    {"topic": "Lists", "level": "Beginner", "question": "Which method adds an item to the end of a list?", "options": ["add()", "append()", "insert()", "push()"], "answer": "append()"},
    {"topic": "Lists", "level": "Intermediate", "question": "What is the output of [10, 20, 30][1]?", "options": ["10", "20", "30", "Error"], "answer": "20"},
    {"topic": "Lists", "level": "Intermediate", "question": "Which method removes an item by its value?", "options": ["delete()", "remove()", "pop()", "clear()"], "answer": "remove()"},
    {"topic": "Lists", "level": "Intermediate", "question": "What does len([1, 2, 3, 4]) return?", "options": ["3", "4", "5", "10"], "answer": "4"},
    {"topic": "Lists", "level": "Advanced", "question": "What is the output of [1, 2] + [3, 4]?", "options": ["[1, 2, 3, 4]", "[4, 6]", "[1, 2]", "Error"], "answer": "[1, 2, 3, 4]"},
    {"topic": "Lists", "level": "Advanced", "question": "What does list slicing numbers[1:3] select?", "options": ["Index 1 only", "Index 1 and 2", "Index 1, 2 and 3", "All elements"], "answer": "Index 1 and 2"},
    {"topic": "Lists", "level": "Advanced", "question": "Which method sorts a list in place?", "options": ["sorted()", "sort()", "order()", "arrange()"], "answer": "sort()"}
]   




# DASHBOARD
if page == "Dashboard":

    st.title("🎓 Welcome to Knowledge Map AI")

    st.subheader("Your Personal Learning Dashboard")

    student_name = st.text_input("Enter your student name")

    if st.button("View My Dashboard"):

        if student_name.strip():

            progress = get_student_progress(student_name.strip())

            if progress:

                total_quizzes = len(progress)

                average_score = sum(
                    item["attempt"][4] for item in progress
                ) / total_quizzes

                latest_topics = progress[0]["topics"]

                strong_topics = sum(
                    1 for topic, result in latest_topics
                    if result == "Strong"
                )

                weak_topics = sum(
                    1 for topic, result in latest_topics
                    if result == "Needs Improvement"
                )

                col1, col2 = st.columns(2)

                with col1:
                    st.metric("Total Quizzes", total_quizzes)

                with col2:
                    st.metric("Average Score", f"{average_score:.1f}%")

                col3, col4 = st.columns(2)

                with col3:
                    st.metric("Strong Topics", strong_topics)

                with col4:
                    st.metric("Weak Topics", weak_topics)

                st.subheader("Your Performance Over Time")

                chart_data = pd.DataFrame({
                    "Quiz": [
                        f"Quiz {i+1}"
                        for i in range(total_quizzes)
                    ],
                    "Percentage": [
                        item["attempt"][4]
                        for item in reversed(progress)
                    ]
                })

                st.line_chart(
                    chart_data.set_index("Quiz")
                )

            else:
                st.warning("No quiz records found for this student.")

        else:
            st.warning("Please enter your name.")
# STUDENT REGISTRATION
elif page == "Student Registration":

    st.title("🧑‍🎓 Student Registration")

    student_name = st.text_input("Enter your full name")

    if st.button("Register"):

        if student_name.strip():

            student_id = add_student(student_name.strip())

            st.success("Registration successful!")

            st.write("Your Student ID:", student_id)

        else:
            st.warning("Please enter your name.")

# TAKE A QUIZ
elif page == "Take a Quiz":

    st.title("📝 Take a Quiz")
    difficulty = st.selectbox(
       "Choose Difficulty Level",
       ["Beginner", "Intermediate", "Advanced"]
)

    quiz_questions = [
      q for q in questions
      if q["level"] == difficulty
]

    student_name = st.text_input("Enter your name")

    st.write("Answer all the questions below.")

    selected_answers = []

    for i, question in enumerate(quiz_questions):

        st.subheader(f"Question {i + 1}")
        st.write(question["question"])

        answer = st.radio(
            f"Choose your answer for Question {i + 1}",
            question["options"],
            key=f"quiz_answer_{i}"
        )

        selected_answers.append(answer)

    if st.button("Submit Quiz"):

        if student_name.strip():

            score = 0
            topic_results = {}

            for i, question in enumerate(quiz_questions):
                topic = question["topic"]

                if topic not in topic_results:
                    topic_results[topic] = {"correct": 0, "total": 0}

                topic_results[topic]["total"] += 1

                if selected_answers[i] == question["answer"]:
                    score += 1
                    topic_results[topic]["correct"] += 1

            for topic in topic_results:
                correct = topic_results[topic]["correct"]
                total = topic_results[topic]["total"]

                topic_results[topic] = predict_topic(correct, total)

            total_questions = len(quiz_questions)
            percentage = (score / total_questions) * 100

            student_id = add_student(student_name.strip())

            save_quiz_result(
                student_id,
                "Python",
                score,
                total_questions,
                percentage,
                topic_results
            )

            st.success("Quiz submitted successfully!")

            st.write(f"Your Score: {score}/{total_questions}")
            st.write(f"Your Percentage: {percentage:.0f}%")

            if percentage >= 80:
                st.success("Excellent performance!")

            elif percentage >= 50:
                st.info("Good work! Keep practising.")

            else:
                st.warning("You need more practice. Keep learning!")

        else:
            st.warning("Please enter your name.")


# FINAL PRACTICE TEST
elif page == "Final Practice Test":

    st.title("🏆 Final Practice Test")

    student_name = st.text_input("Enter your name")

    st.write("Answer all the questions in the final test.")

    final_answers = []

    for i, question in enumerate(questions):

        st.subheader(f"Question {i + 1}")
        st.write(question["question"])

        answer = st.radio(
            f"Select your answer for Final Question {i + 1}",
            question["options"],
            key=f"final_answer_{i}"
        )

        final_answers.append(answer)

    if st.button("Submit Final Test"):

        if student_name.strip():

            score = 0
            topic_results = {}

            for i, question in enumerate(questions):

                topic = question["topic"]

                if topic not in topic_results:
                    topic_results[topic] = {
                        "correct": 0,
                        "total": 0
                    }

                topic_results[topic]["total"] += 1

                if final_answers[i] == question["answer"]:
                    score += 1
                    topic_results[topic]["correct"] += 1

            for topic in topic_results:

                correct = topic_results[topic]["correct"]
                total = topic_results[topic]["total"]

                if correct / total >= 0.7:
                    topic_results[topic] = "Strong"
                else:
                    topic_results[topic] = "Needs Improvement"

            total_questions = len(questions)
            percentage = (score / total_questions) * 100

            student_id = add_student(student_name.strip())

            save_quiz_result(
                student_id,
                "Python Final Test",
                score,
                total_questions,
                percentage,
                topic_results
            )

            st.success("Final test completed!")

            st.write(f"Your Final Score: {score}/{total_questions}")
            st.write(f"Your Percentage: {percentage:.0f}%")

            if percentage >= 80:
                st.success("Excellent! You have a strong understanding.")

            elif percentage >= 50:
                st.info("Good effort! Practise the topics you missed.")

            else:
                st.error("You need more practice. Keep learning!")

        else:
            st.warning("Please enter your name.")
# MY PROGRESS
elif page == "My Progress":

    st.title("📊 My Learning Progress")

    student_name = st.text_input("Enter your student name")

    if st.button("View My Progress"):

        if student_name.strip():

            progress = get_student_progress(student_name.strip())

            if progress:

                st.success("Your quiz history")

                for item in progress:

                    attempt = item["attempt"]

                    st.subheader(f"Quiz Date: {attempt[5]}")
                    st.write(f"Subject: {attempt[1]}")
                    st.write(f"Score: {attempt[2]} / {attempt[3]}")
                    st.write(f"Percentage: {attempt[4]:.0f}%")

                    st.write("Topic-wise Performance:")

                    for topic, result in item["topics"]:

                        if result == "Strong":
                            card_class = "strong-card"
                            symbol = "✓"
                        else:
                            card_class = "weak-card"
                            symbol = "!"

                        st.markdown(
                            f"""
                            <div class="topic-card {card_class}">
                                <div class="topic-name">{topic}</div>
                                <div class="topic-status">
                                    {symbol} {result}
                                </div>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                    st.divider()

            else:
                st.warning("No quiz results found for this student.")

        else:
            st.warning("Please enter your student name.")


# RECOMMENDATIONS
elif page == "Recommendations":

    st.title("🎯 Personalized Recommendations")

    student_name = st.text_input("Enter your student name")

    if st.button("Get My Recommendations"):

        if student_name.strip():

            progress = get_student_progress(student_name.strip())

            if progress:

                latest_attempt = progress[0]

                st.success("Your personalized study recommendations")

                for topic, result in latest_attempt["topics"]:

                    if result == "Needs Improvement":

                        st.warning(f"Improve your {topic} knowledge")

                        if topic == "Variables":
                            st.write(
                                "Practise creating variables and assigning values."
                            )

                        elif topic == "Data Types":
                            st.write(
                                "Revise int, float, string and boolean data types."
                            )

                        elif topic == "Loops":
                            st.write(
                                "Practise for loops and while loops."
                            )

                        elif topic == "Functions":
                            st.write(
                                "Learn functions using def, parameters and return."
                            )

                        elif topic == "Lists":
                            st.write(
                                "Practise creating, accessing and updating lists."
                            )

                    else:
                        st.success(
                            f"Good job! You are doing well in {topic}."
                        )

            else:
                st.warning(
                    "No quiz results found. Please take a quiz first."
                )

        else:
            st.warning("Please enter your student name.")


# KNOWLEDGE GAP ANALYSIS
elif page == "Knowledge Gap Analysis":

    st.title("🔍 Knowledge Gap Analysis")

    student_name = st.text_input("Enter your student name")

    if st.button("Analyze My Knowledge Gaps"):

        if student_name.strip():

            progress = get_student_progress(student_name.strip())

            if progress:

                latest_attempt = progress[0]
                topics = latest_attempt["topics"]

                weak_topics = [
                    topic
                    for topic, result in topics
                    if result == "Needs Improvement"
                ]

                strong_topics = [
                    topic
                    for topic, result in topics
                    if result == "Strong"
                ]

                st.subheader("Your Knowledge Analysis")

                st.write("Topic-wise Performance Chart")

                chart_data = pd.DataFrame(
                    {
                        "Performance": [
                            len(strong_topics),
                            len(weak_topics)
                        ]
                    },
                    index=["Strong", "Needs Improvement"]
                )

                st.bar_chart(chart_data)

                st.write(f"Strong Topics: {len(strong_topics)}")
                st.write(f"Weak Topics: {len(weak_topics)}")

                if weak_topics:

                    st.warning("Topics that need improvement:")

                    for topic in weak_topics:
                        st.write(f"• {topic}")

                else:
                    st.success("Excellent! No weak topics found.")

                if strong_topics:

                    st.success("Topics you understand well:")

                    for topic in strong_topics:
                        st.write(f"✓ {topic}")

            else:
                st.warning(
                    "No quiz results found. Please take a quiz first."
                )

        else:
            st.warning("Please enter your student name.")
# LEARNING RESOURCES
elif page == "Learning Resources":

    st.title("📚 Learning Resources")

    st.write(
        "Learn new concepts, discover your knowledge level "
        "and improve your weak topics."
    )

    mode = st.radio(
        "Choose your learning mode:",
        ["Learn", "Discover", "Improve"],
        horizontal=True
    )

    student_name = st.text_input("Enter your student name")

    if st.button("Start Learning"):

        if student_name.strip():

            progress = get_student_progress(student_name.strip())

            if progress:

                latest_attempt = progress[0]

                weak_topics = [
                    topic
                    for topic, result in latest_attempt["topics"]
                    if result == "Needs Improvement"
                ]

                strong_topics = [
                    topic
                    for topic, result in latest_attempt["topics"]
                    if result == "Strong"
                ]

                # LEARN MODE
                if mode == "Learn":

                    st.subheader("📖 Learn Your Weak Topics")

                    if weak_topics:

                        lessons = {
                            "Variables": {
                                "explanation": "Variables store information in Python.",
                                "code": 'name = "Suba"\nage = 20\nprint(name)',
                                "question": "Which symbol assigns a value?",
                                "options": ["+", "=", "==", "*"],
                                "answer": "="
                            },

                            "Data Types": {
                                "explanation": "Data types tell us what kind of value is stored.",
                                "code": 'age = 20\nname = "Suba"\nprice = 25.5\nprint(type(age))',
                                "question": "Which data type stores True or False?",
                                "options": ["int", "float", "bool", "string"],
                                "answer": "bool"
                            },

                            "Loops": {
                                "explanation": "Loops repeat a block of code.",
                                "code": 'for i in range(5):\n    print(i)',
                                "question": "Which keyword creates a loop?",
                                "options": ["if", "for", "def", "print"],
                                "answer": "for"
                            },

                            "Functions": {
                                "explanation": "Functions are reusable blocks of code.",
                                "code": 'def greet():\n    print("Hello!")\ngreet()',
                                "question": "Which keyword creates a function?",
                                "options": ["for", "if", "def", "class"],
                                "answer": "def"
                            },

                            "Lists": {
                                "explanation": "Lists store multiple values in one variable.",
                                "code": 'fruits = ["Apple", "Mango", "Banana"]\nprint(fruits)',
                                "question": "Which brackets create a list?",
                                "options": ["()", "{}", "[]", "<>"],
                                "answer": "[]"
                            }
                        }

                        for topic in weak_topics:

                            lesson = lessons.get(topic)

                            if lesson:

                                st.markdown(f"### {topic}")

                                st.write(lesson["explanation"])

                                st.code(
                                    lesson["code"],
                                    language="python"
                                )

                                st.write(lesson["question"])

                                selected_answer = st.radio(
                                    "Choose your answer:",
                                    lesson["options"],
                                    key=f"learn_{topic}"
                                )

                                if st.button(
                                    "Check Answer",
                                    key=f"check_{topic}"
                                ):

                                    if selected_answer == lesson["answer"]:
                                        st.success("Correct answer! Well done.")
                                    else:
                                        st.error(
                                            f"Incorrect. Correct answer: {lesson['answer']}"
                                        )

                    else:
                        st.success(
                            "Excellent! You have no weak topics. Keep learning!"
                        )


                # DISCOVER MODE
                elif mode == "Discover":

                    st.subheader("🔎 Discover Your Knowledge")

                    st.write("Your latest topic-wise performance:")

                    for topic, result in latest_attempt["topics"]:

                        if result == "Strong":
                            st.success(f"{topic}: Strong")

                        else:
                            st.warning(
                                f"{topic}: Needs Improvement"
                            )


                # IMPROVE MODE
                elif mode == "Improve":

                    st.subheader("🚀 Improve Your Knowledge")

                    if weak_topics:

                        for topic in weak_topics:

                            st.warning(f"Practise {topic}")

                            if topic == "Variables":
                                st.write(
                                    "Create variables and practise assigning different values."
                                )

                            elif topic == "Data Types":
                                st.write(
                                    "Practise int, float, string and boolean values."
                                )

                            elif topic == "Loops":
                                st.write(
                                    "Write programs using for loops and while loops."
                                )

                            elif topic == "Functions":
                                st.write(
                                    "Create functions using def, parameters and return."
                                )

                            elif topic == "Lists":
                                st.write(
                                    "Practise adding, removing and accessing list items."
                                )

                    else:
                        st.success(
                            "Excellent! All your topics are strong. Keep practising."
                        )

            else:
                st.warning(
                    "No quiz results found. Please take a quiz first."
                )

        else:
            st.warning("Please enter your student name.")