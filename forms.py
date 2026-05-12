from flask_wtf import FlaskForm
from wtforms import StringField, EmailField, SelectField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Length, Optional


class FeedbackForm(FlaskForm):
    # Поле "Имя" - обязательно для заполнения (DataRequired)
    name = StringField(
        'Ваше имя',
        validators=[
            DataRequired(message="Пожалуйста, укажите ваше имя"),
            Length(min=2, max=50, message="Имя должно содержать от 2 до 50 символов")
        ]
    )

    # Поле "Email" - обязательно и должно быть корректным email (DataRequired + Email)
    email = EmailField(
        'Email',
        validators=[
            DataRequired(message="Email обязателен для обратной связи"),
            Email(message="Введите корректный email адрес (например, name@domain.com)")
        ]
    )

    # Поле "Рейтинг" - обязательно (DataRequired)
    rating = SelectField(
        'Оценка',
        choices=[('1', '1 - Очень плохо'), ('2', '2 - Плохо'), ('3', '3 - Нормально'),
                 ('4', '4 - Хорошо'), ('5', '5 - Отлично')],
        validators=[DataRequired(message="Пожалуйста, оцените наш сервис")]
    )

    # Поле "Сообщение" - с минимальной длиной (Length)
    message = TextAreaField(
        'Ваше сообщение',
        validators=[
            DataRequired(message="Пожалуйста, напишите сообщение"),
            Length(min=10, max=500, message="Сообщение должно содержать от 10 до 500 символов")
        ]
    )

    submit = SubmitField('Отправить отзыв')

    # Обоснование валидаторов:
    # 1. DataRequired - используется для 4 полей, потому что все они критически важны
    #    для получения полноценного отзыва от пользователя.
    # 2. Email - проверяет корректность email адреса, чтобы мы могли связаться
    #    с пользователем при необходимости.
    # 3. Length - ограничивает длину имени (2-50 символов) и сообщения (10-500),
    #    чтобы предотвратить слишком короткие бессмысленные ответы или спам.