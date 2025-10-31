# Flask Application

This is a Flask application that demonstrates encryption and decryption of data using XOR cipher.

## Requirements

* Python 3.x
* pipx (recommended)

## Commands

* `pip install --upgrade flask`
* `pipx update flask`
* `pipx install --allow-root --upgrade flask`
* `sudo apt-get remove python3-pip flask`
* `rm cert.pem key.pem`

## Usage

1. Run the Flask application using `flask run`.
2. Use `curl` or a web browser to access the application at `http://localhost:9200/`.
3. To store encrypted data, use the `com` query parameter with a base64-encoded string.
4. To decrypt data, use the `showMSG` endpoint with the `mode=codes` query parameter.

## Security

* Use HTTPS protocol instead of plain HTTP.
* Store sensitive data like encryption keys in environment variables or a secure storage solution.

## Code Improvements

* Use environment variables for storing sensitive data.
* Implement error handling and logging mechanisms.
* Improve code organization and readability using functions and modules.
