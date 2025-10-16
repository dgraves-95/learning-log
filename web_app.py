# SRD Section 2 – Application Core
# This file defines the main Flask web application for Project 3: Web Application.
# It includes route definitions for homepage rendering, form handling, and data visualization.
# The logic here fulfills SRD requirements for:
# - Initializing the Flask environment
# - Handling user input via POST requests
# - Generating dynamic content using Plotly and Pandas
# - Rendering HTML templates for user interaction and output display
# All major features are traceable to SRD Section 2 and are supported by unit tests in the P3 test documents.

from flask import Flask, render_template, request
import pandas as pd
import plotly.express as px

app = Flask(__name__)

# Route: Homepage
@app.route('/')
def home():
    # SRD Ref: Section 2.1 – Homepage Route
    return render_template('index.html')

# Route: Form Submission
@app.route('/submit', methods=['POST'])
def submit():
    # SRD Ref: Section 2.2 – Form Handling
    user_input = request.form.get('user_input')
    return render_template('result.html', user_input=user_input)

# Route: Data Visualization
@app.route('/visualize')
def visualize():
    # SRD Ref: Section 2.3 – Data Visualization with Plotly
    df = pd.DataFrame({
        'Category': ['A', 'B', 'C'],
        'Value': [10, 20, 30]
    })
    fig = px.bar(df, x='Category', y='Value', title='Sample Bar Chart')
    graph_html = fig.to_html(full_html=False)
    return render_template('visualize.html', graph_html=graph_html)

if __name__ == '__main__':
    app.run(debug=True)