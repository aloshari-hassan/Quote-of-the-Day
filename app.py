# app.py
# This is a simple "Quote of the Day" web application using the Flask framework.

import random
from flask import Flask, render_template

# Initialize the Flask application
app = Flask(__name__)

# A list of quotes with text and author separated
quotes = [
    {"text": "The only way to do great work is to love what you do.", "author": "Steve Jobs"},
    {"text": "Innovation distinguishes between a leader and a follower.", "author": "Steve Jobs"},
    {"text": "Strive not to be a success, but rather to be of value.", "author": "Albert Einstein"},
    {"text": "The mind is everything. What you think you become.", "author": "Buddha"},
    {"text": "The best way to predict the future is to create it.", "author": "Peter Drucker"},
    {"text": "Life is what happens when you're busy making other plans.", "author": "John Lennon"},
    {"text": "Spread love everywhere you go. Let no one ever come to you without leaving happier.", "author": "Mother Teresa"},
    {"text": "The future belongs to those who believe in the beauty of their dreams.", "author": "Eleanor Roosevelt"},
    {"text": "Whoever is happy will make others happy too.", "author": "Anne Frank"},
    {"text": "Do not go where the path may lead, go instead where there is no path and leave a trail.", "author": "Ralph Waldo Emerson"}
]

# Define a route for the root URL ("/")
@app.route('/')
def get_random_quote():
    """
    This function is executed when a user visits the root URL.
    It returns a random quote from the list.
    """
    # Select a random quote from the list
    quote = random.choice(quotes)
    # Render the template with the quote data
    return render_template('index.html', 
                         quote_text=quote["text"], 
                         quote_author=quote["author"])

# This block ensures that the development server runs only when the script is executed directly
# (not when it's imported as a module).
if __name__ == '__main__':
    # The app will run on host 0.0.0.0 to be accessible from outside the container,
    # and on port 5000. Debug mode is off for a production-like environment.
    app.run(host='0.0.0.0', port=5000, debug=False)
