from flask import Flask, render_template, redirect, url_for, flash, request
import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here-change-in-production'


@app.route('/')
def home():
    """Статический маршрут - главная страница"""
    return render_template('index.html', year=datetime.datetime.now().year)


@app.route('/about')
def about():
    """Динамический маршрут (статическая страница, но маршрут динамический по имени)"""
    title = "О проекте"
    return render_template('about.html', title=title, year=datetime.datetime.now().year)


@app.route('/feedback', methods=['GET', 'POST'])
def feedback():
    """Маршрут, обрабатывающий POST-запросы"""
    if request.method == 'POST':
        # Получаем данные из формы
        name = request.form.get('name')
        email = request.form.get('email')
        rating = request.form.get('rating')
        message = request.form.get('message')

        # Валидация данных
        errors = []

        if not name or len(name) < 2 or len(name) > 50:
            errors.append("Имя должно быть от 2 до 50 символов")

        if not email or '@' not in email or '.' not in email:
            errors.append("Введите корректный email адрес")

        if not message or len(message) < 10 or len(message) > 500:
            errors.append("Сообщение должно быть от 10 до 500 символов")

        if not rating:
            errors.append("Пожалуйста, выберите оценку")

        if errors:
            for error in errors:
                flash(error, 'danger')
        else:
            # Здесь можно сохранить данные в БД или отправить email
            print(f"Получен фидбек от {name}")
            print(f"Email: {email}")
            print(f"Рейтинг: {rating}")
            print(f"Сообщение: {message}")

            flash('Спасибо за ваш отзыв!', 'success')
            return redirect(url_for('feedback'))

    return render_template('feedback.html', year=datetime.datetime.now().year)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)