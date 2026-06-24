from flask import Flask
from pymongo import MongoClient

app = Flask(__name__)

# MongoDB Connection
client = MongoClient("mongodb://localhost:27017/")
db = client["mindmapstudio"]
tasks = db["tasks"]

# Insert sample data if collection is empty
tasks.delete_many({})

tasks.insert_many([
    {"task": "Learn Python", "status": "To Do"},
    {"task": "Project Submission", "status": "To Do"},
    {"task": "Frontend Design", "status": "In Progress"},
    {"task": "Install Python", "status": "Done"}
])
@app.route("/")
def home():
    todo = list(tasks.find({"status": "To Do"}))
    progress = list(tasks.find({"status": "In Progress"}))
    done = list(tasks.find({"status": "Done"}))

    html = """
    <html>
    <head>
        <title>MindMap Studio</title>
        <style>
            body{
                font-family: Arial;
                background:#f4f4f4;
                text-align:center;
            }
            .board{
                display:flex;
                justify-content:center;
                gap:20px;
                margin-top:30px;
            }
            .column{
                width:250px;
                background:white;
                padding:15px;
                border-radius:10px;
                box-shadow:0 0 10px gray;
            }
            .task{
                background:#4da6ff;
                color:white;
                padding:10px;
                margin:10px 0;
                border-radius:5px;
            }
        </style>
    </head>
    <body>
        <h1>MindMap Studio</h1>
        <div class="board">

            <div class="column">
                <h2>To Do</h2>
    """

    for t in todo:
        html += f"<div class='task'>{t['task']}</div>"

    html += """
            </div>

            <div class="column">
                <h2>In Progress</h2>
    """

    for t in progress:
        html += f"<div class='task'>{t['task']}</div>"

    html += """
            </div>

            <div class="column">
                <h2>Done</h2>
    """

    for t in done:
        html += f"<div class='task'>{t['task']}</div>"

    html += """
            </div>

        </div>
    </body>
    </html>
    """

    return html

if __name__ == "__main__":
    app.run(debug=True)