from flask import Flask

# Ініціалізація додатка
app = Flask(__name__)

# 1. Головна сторінка (маршрут "/")
@app.route("/")
def home():
    return "<h1>Вітання! Це мій перший сервер на Flask!</h1>"

# 2. Сторінка "Про нас" (маршрут "/about")
@app.route("/about")
def about():
    return "<p>Цей вебсайт створено студентом 1-го курсу на занятті з фреймворків.</p>"

# 3. Динамічна сторінка, яка вітає користувача за іменем (маршрут "/user/<name>")
@app.route("/user/<name>")
def greet_user(name):
    return f"<h2>Привіт, {name}! Ласкаво просимо на наш сервер.</h2>"

# Запуск сервера в режимі налагодження (debug)
if __name__ == "__main__":
    app.run(debug=True)

