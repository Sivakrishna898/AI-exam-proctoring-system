from flask import Flask

app = Flask(__name__)

@app.route('/')

def home():

    return """
    <h1>AI Exam Proctoring System</h1>
    <h2>Status : Monitoring Active</h2>
    """

if __name__ == "__main__":
    app.run(debug=True)