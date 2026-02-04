from flask import Flask, render_template_string, request
import sys
import os

# Импорт функций из caesar_lab.py
sys.path.append(os.path.dirname(__file__))
try:
    from caesar_lab import caesar_encrypt, caesar_decrypt
except:
    print('Could not import from caesar_lab.py')

app = Flask(__name__)

html = '''
<!DOCTYPE html>
<html>
<head><title>Caesar Cipher Lab</title></head>
<body>
<h1>Caesar Cipher Laboratory</h1>
<form method='POST'>
<textarea name='text'></textarea><br>
<input type='number' name='shift' value='3'><br>
<button name='action' value='encrypt'>Encrypt</button>
<button name='action' value='decrypt'>Decrypt</button>
</form>
{% if result %}<p>Result: {{ result }}</p>{% endif %}
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        text = request.form.get('text', '')
        shift = int(request.form.get('shift', 3))
        action = request.form.get('action', '')
        if action == 'encrypt':
            result = caesar_encrypt(text, shift)
        elif action == 'decrypt':
            result = caesar_decrypt(text, shift)
    return render_template_string(html, result=result)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
