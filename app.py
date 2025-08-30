# app.py (Version 2)
# This is a "Quote of the Day" JSON API using the Flask framework.

import random
from flask import Flask, jsonify

# Initialize the Flask application
app = Flask(__name__)

# A list of quote dictionaries. This is a more structured way to hold the data.
quotes = [
    {
        "quote": "The only way to do great work is to love what you do.",
        "author": "Steve Jobs"
    },
    {
        "quote": "Innovation distinguishes between a leader and a follower.",
        "author": "Steve Jobs"
    },
    {
        "quote": "Strive not to be a success, but rather to be of value.",
        "author": "Albert Einstein"
    },
    {
        "quote": "The mind is everything. What you think you become.",
        "author": "Buddha"
    },
    {
        "quote": "The best way to predict the future is to create it.",
        "author": "Peter Drucker"
    }
]

# Define a route for the /api/quote URL
@app.route('/api/quote')
def get_random_quote():
    """
    This function is executed when a user visits the /api/quote URL.
    It returns a random quote object in JSON format.
    """
    # Select a random quote dictionary from the list
    random_quote = random.choice(quotes)
    
    # Use jsonify to send the data as a JSON response
    return jsonify(random_quote)

# This block ensures that the development server runs only when the script is executed directly
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
