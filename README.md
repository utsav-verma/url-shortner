
# URL Shortener

This is a simple URL shortener web application built with Python and Flask.

## How it works

The application allows you to enter a long URL and generates a shorter, unique URL for it. When you visit the short URL, you are redirected to the original long URL.

### Files

*   `app.py`: The main Flask application file. It contains the logic for generating short URLs, handling redirection, and rendering the HTML template.
*   `templates/index.html`: The HTML template for the user interface. It contains a form for submitting long URLs and displays the generated short URL.
*   `urls.json`: A JSON file used to store the mapping between short URLs and long URLs.

### How to run the application

1.  Make sure you have Python and Flask installed.
2.  Run the `app.py` file:

    ```
    python app.py
    ```

3.  Open your web browser and go to `http://127.0.0.1:5000/`.

### Explanation of the code

*   **`app.py`**

    *   The `generate_short_url()` function creates a random 6-character string to be used as the short URL.
    *   The `index()` function handles both GET and POST requests to the root URL (`/`).
        *   When a GET request is received, it simply renders the `index.html` template.
        *   When a POST request is received (i.e., when the user submits the form), it gets the long URL from the form, generates a short URL, stores the mapping in the `url_mapping` dictionary, saves the dictionary to the `urls.json` file, and then renders the `index.html` template with the generated short URL.
    *   The `redirect_to_url()` function handles requests to the short URLs. It looks up the short URL in the `url_mapping` dictionary and redirects the user to the corresponding long URL. If the short URL is not found, it returns a "URL not found" error.
    *   The `if __name__ == '__main__':` block ensures that the application only runs when the script is executed directly. It also loads the URL mappings from the `urls.json` file when the application starts.

*   **`templates/index.html`**

    *   This is a simple HTML file that contains a form with a text input for the long URL and a submit button.
    *   It uses a Jinja2 template to display the generated short URL if it exists.
