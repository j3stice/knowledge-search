from flask import Flask, render_template, request
from indexer import build_index
from searcher import search
import os

app = Flask(__name__)  # Create Flask app instance

INDEX_FOLDER = "data"
index = build_index(INDEX_FOLDER)  # Build inverted index from text files

# Home page route
@app.route("/")
def home():
    return render_template("index.html")  # Render search form

# Results page route
@app.route("/results", methods=["POST"])
def results():
    query = request.form.get("query", "")           # Get user query from form

    #Error handling: empty query
    if not query.strip():
        return render_template("index.html", error="Please enter a search term")
    
    matches = search(index, query)                 # Get search results with snippets & highlighting
    
    #handle no matches explicitly
    if not matches:
        return render_template("results.html", query=query, matches=[], error="No results found")  

    return render_template("results.html", query=query, matches=matches)

# Run the Flask server
if __name__ == "__main__":
    app.run(debug=True)  # debug=True reloads app automatically on changes