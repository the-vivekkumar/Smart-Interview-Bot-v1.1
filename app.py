from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

# HR Interview Questions
questions = [
    "Tell me about yourself.",
    "Why should we hire you?",
    "What are your strengths?",
    "What are your weaknesses?",
    "Where do you see yourself in 5 years?"
]

# Keywords for evaluation
keywords = {
    "Tell me about yourself.": [
        "mca", "student", "projects", "skills",
        "background", "experience", "learning",
        "technology", "development", "career", "growth"
    ],

    "Why should we hire you?": [
        "skills", "contribute", "team",
        "growth", "dedicated", "value",
        "performance", "responsible"
    ],

    "What are your strengths?": [
        "problem", "communication",
        "team", "adaptable",
        "hardworking", "learning", "discipline"
    ],

    "What are your weaknesses?": [
        "improve", "learning",
        "perfectionist", "time",
        "detail", "growth"
    ],

    "Where do you see yourself in 5 years?": [
        "career", "growth",
        "experience", "leadership",
        "responsibility", "expertise",
        "contribute"
    ]
}

current_index = 0
total_score = 0
answered = 0
skipped = 0


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/start")
def start():
    global current_index, total_score, answered, skipped
    current_index = 0
    total_score = 0
    answered = 0
    skipped = 0

    return jsonify({"question": questions[current_index]})


@app.route("/submit", methods=["POST"])
def submit():
    global current_index, total_score, answered

    data = request.json
    user_answer = data["answer"].lower()

    # Remove punctuation
    user_answer = re.sub(r'[^\w\s]', '', user_answer)
    user_words = user_answer.split()

    current_question = questions[current_index]
    expected_keywords = keywords[current_question]

    matched = 0

    for word in expected_keywords:
        if word in user_words:
            matched += 1

    # Score for this question (out of 100)
    question_percentage = (matched / len(expected_keywords)) * 100

    # Add to total score
    total_score += question_percentage
    answered += 1

    current_index += 1

    if current_index >= len(questions):
        return jsonify({"completed": True})

    return jsonify({"question": questions[current_index]})


@app.route("/skip", methods=["POST"])
def skip():
    global current_index, skipped

    skipped += 1
    current_index += 1

    if current_index >= len(questions):
        return jsonify({"completed": True})

    return jsonify({"question": questions[current_index]})


@app.route("/result")
def result():
    total_questions = len(questions)

    # Final score calculated based on total questions
    final_percentage = round(total_score / total_questions)

    return jsonify({
        "total_questions": total_questions,
        "answered": answered,
        "skipped": skipped,
        "percentage": final_percentage
    })


if __name__ == "__main__":
    app.run(debug=True)