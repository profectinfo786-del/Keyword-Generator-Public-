from flask import Flask, render_template_string, request
import requests
import json

app = Flask(__name__)

# HTML template
HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Free Keyword Generator</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background: #f9f9f9; }
        h1 { color: #333; }
        form { margin-bottom: 20px; }
        input[type=text] { padding: 10px; width: 300px; }
        button { padding: 10px; background: #4CAF50; color: white; border: none; cursor: pointer; }
        button:hover { background: #45a049; }
        ul { list-style-type: none; padding: 0; }
        li { padding: 5px 0; }
        .container { max-width: 600px; margin: auto; background: white; padding: 20px; border-radius: 10px; box-shadow: 0 0 10px rgba(0,0,0,0.1); }
    </style>
</head>
<body>
    <div class="container">
        <h1>Free Keyword Generator</h1>
        <form method="post">
            <input type="text" name="keyword" placeholder="Enter a keyword" required>
            <button type="submit">Generate</button>
        </form>
        {% if suggestions %}
        <h2>Suggestions for "{{ keyword }}"</h2>
        <ul>
            {% for s in suggestions %}
                <li>{{ s }}</li>
            {% endfor %}
        </ul>
        {% endif %}
    </div>
</body>
</html>
"""

def get_google_suggestions(keyword):
    url = "http://suggestqueries.google.com/complete/search"
    params = {"client": "firefox", "q": keyword}
    response = requests.get(url, params=params)
    return json.loads(response.text)[1]

@app.route("/", methods=["GET", "POST"])
def home():
    suggestions = []
    keyword = ""
    if request.method == "POST":
        keyword = request.form["keyword"]
        suggestions = get_google_suggestions(keyword)
    return render_template_string(HTML, suggestions=suggestions, keyword=keyword)

if __name__ == "__main__":
    app.run(debug=True)
