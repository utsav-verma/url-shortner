
from flask import Flask, render_template, request, redirect, url_for
import string
import random
import json

app = Flask(__name__)
url_mapping = {}

def generate_short_url():
    characters = string.ascii_letters + string.digits
    short_url = ''.join(random.choice(characters) for _ in range(6))
    return short_url

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        long_url = request.form['long_url']
        short_url = generate_short_url()
        url_mapping[short_url] = long_url
        with open('urls.json', 'w') as f:
            json.dump(url_mapping, f)
        return render_template('index.html', short_url=short_url)
    return render_template('index.html')

@app.route('/<short_url>')
def redirect_to_url(short_url):
    if short_url in url_mapping:
        long_url = url_mapping[short_url]
        return redirect(long_url)
    else:
        return "URL not found", 404

if __name__ == '__main__':
    try:
        with open('urls.json', 'r') as f:
            url_mapping = json.load(f)
    except FileNotFoundError:
        pass
    app.run(debug=True)
