FROM python:3.11-alpine

WORKDIR /app

# Устанавливаем зависимости
RUN apk add --no-cache bash nano

# Копируем код лаборатории
COPY caesar_lab.py .

# Создаем простой веб-интерфейс
COPY <<'EOF' /app/web_interface.py
from flask import Flask, render_template_string, request
import subprocess

app = Flask(__name__)

HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>Лаборатория: Шифр Цезаря</title>
    <style>
        body { font-family: Arial; padding: 20px; background: #f0f0f0; }
        .container { max-width: 800px; margin: auto; background: white; padding: 30px; border-radius: 10px; }
        textarea { width: 100%; height: 100px; }
        .output { background: #e8f4f8; padding: 15px; margin: 10px 0; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🔐 Лаборатория: Шифр Цезаря</h1>
        <p>Красноярский колледж отраслевых технологий</p>
        
        <h3>Шифрование:</h3>
        <form method="POST">
            <textarea name="text" placeholder="Введите текст..."></textarea><br>
            <input type="number" name="shift" placeholder="Сдвиг" min="1" max="32"><br>
            <button name="action" value="encrypt">Зашифровать</button>
            <button name="action" value="decrypt">Расшифровать</button>
        </form>
        
        {% if result %}
        <div class="output">
            <strong>Результат:</strong><br>
            {{ result }}
        </div>
        {% endif %}
        
        <h3>Или запустите консольную версию:</h3>
        <code>docker exec -it krasctf-caesar-lab-1 python caesar_lab.py</code>
    </div>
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
        
        # Импортируем функции из нашего модуля
        import caesar_lab
        if action == 'encrypt':
            result = caesar_lab.caesar_encrypt(text, shift)
        else:
            result = caesar_lab.caesar_decrypt(text, shift)
    
    return render_template_string(HTML, result=result)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
EOF

# Устанавливаем Flask
RUN pip install --no-cache-dir flask

EXPOSE 8080

# Запускаем веб-интерфейс
CMD ["python", "web_interface.py"]
