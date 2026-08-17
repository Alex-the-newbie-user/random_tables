from flask import Flask, render_template

events = [
    {"id": 1, "title": "Введение в Flask", "speaker": "Иван Иванов", "time": "10:00", "is_online": True, "description": "Узнаем, как создать первое веб-приложение за 15 минут."},
    {"id": 2, "title": "Секреты Jinja2", "speaker": "Петрова Анна Анатольевна", "time": "12:00", "is_online": False, "description": "Глубокое погружение в шаблонизатор: циклы, условия и макросы."},
    {"id": 3, "title": "Деплой приложения", "speaker": "Олег Сидоров", "time": "15:00", "is_online": True, "description": "Пошаговая инструкция по выкладке сайта на реальный сервер."}
]

app = Flask(__name__)

@app.route("/")
def main_page():
    return render_template('index.html', event_dicts=events)

@app.route("/events/<int:id>")
def event_page(id):
    selected_event = None

    for event in events:
        if id==event["id"]:
            selected_event = event

    return render_template('event.html', sel_event=selected_event)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)