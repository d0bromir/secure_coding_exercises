
from flask import Flask, request, jsonify

app = Flask(__name__)

USERS = {
    '1': {'name': 'alice', 'data': 'secret1'},
    '2': {'name': 'bob', 'data': 'secret2'}
}

# Проблем в кода - При въвеждането на адрес /user/1/data се извличат данните на
# потребител 1, но въпреки че има header, който проверя кой е изпращача на http заявката, системата не следи за това
# дали съответния потребител има оторизиран достъп до тази информация.

@app.route('/user/<uid>/data')
def get_data(uid):
    auth = request.headers.get('X-User-ID')

    if not auth:
        return jsonify({'error': 'not authenticated'}), 401

    # Решение - Добавя се допълнителна проверка, която проверява дали ID-то в header частта дали съвпада с ID-то на
    # потребителя, чийто данни за заявени да се покажат на страницата

    if auth != uid:
        return jsonify({'error': 'forbidden'}), 403

    return jsonify({'data': USERS.get(uid, {}).get('data')})
