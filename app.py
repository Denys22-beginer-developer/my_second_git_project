from flask import Flask, render_template, request  # Додали render_template

app = Flask(__name__)

@app.route("/")
def home():
       # Передаємо просту змінну в шаблон
       user = "Студент 1-го курсу"
       return render_template("index.html", username=user)

@app.route("/about")
def about():
      # Створюємо список на Python, який передамо в HTML
      tech_list = ["Git & GitHub", "Python", "Virtual Environments (venv)", "Flask Framework", "Jinja2 Templates"]
      return render_template("about.html", technologies=tech_list)

# Новий маршрут для обробки форми. Дозволяємо і GET (просто відкрити), і POST (відправити дані)
@app.route("/feedback", methods=["GET", "POST"])
def feedback():
      if request.method == "POST":
          # Витягуємо дані з форми за атрибутами 'name'
          form_name = request.form.get("user_name")
          form_message = request.form.get("user_message")

        # Передаємо отримані дані в шаблон успіху
          return render_template("success.html", name=form_name, message=form_message)

      # Якщо користувач просто відкрив сторінку (метод GET) — показуємо порожню форму
      return render_template("feedback.html")


if __name__ == "__main__":
      app.run(debug=True)
