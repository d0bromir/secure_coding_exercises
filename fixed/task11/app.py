"""
Задача 11 — STRIDE: „Е-дневник“ (учебно REST API за оценки)

Минимално Flask API на университетски електронен дневник:
  * студентите влизат, виждат профила и оценките си, списъка на курса и предават домашни;
  * преподавателите поставят/променят оценки; всяка промяна се записва в одитен журнал.

ВНИМАНИЕ: учебен код с умишлени уязвимости. Не го използвайте в реална среда.

Договорености с тестовете (запазете ги и в поправената версия):
  * обектът `app` (Flask приложение);
  * функцията `reset_data()` — възстановява началните данни;
  * глобалната променлива `AUDIT_LOG` — път до одитния журнал (чете се при всеки запис);
  * пътищата на крайните точки (endpoints) и полетата в успешните отговори.
"""
import hashlib
import hmac
import json
import tempfile
from copy import deepcopy
from datetime import datetime, timezone
from os import environ
from pathlib import Path
from secrets import token_urlsafe

from flask import Flask, jsonify, request

from itsdangerous import BadData, URLSafeTimedSerializer

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 1024 * 1024
TOKEN_MAX_AGE = 3600
_signer = URLSafeTimedSerializer(
    environ.get("GRADEBOOK_SIGNING_KEY") or token_urlsafe(32),
    salt="gradebook-access",
)


@app.before_request
def limit_request_size():
    if (request.content_length or 0) > app.config["MAX_CONTENT_LENGTH"]:
        return jsonify(error="заявката е твърде голяма"), 413

# Одитен журнал: по един ред за всяко събитие.
AUDIT_LOG = Path(tempfile.gettempdir()) / "task11_audit.log"

# Демо акаунти (паролите са само за упражнението):
#   ivan / Ivan#2026 (студент), maria / Maria#2026 (студент), prof / Prof#2026 (преподавател)
# ЕГН-тата са фиктивни и нарочно невалидни (месец 13).
_INITIAL_USERS = {
    "ivan": {
        "full_name": "Иван Петров",
        "role": "student",
        "email": "ivan.petrov@students.example.bg",
        "phone": "+359 88 000 0001",
        "egn": "9913010001",
        "password_hash": "pbkdf2_sha256$600000$ffd36d5c0041428a0453dbb018f61493$"
                         "8959b352db2d854e5adcafdc0c7890524a3df5d03a75158b1ddc6158fded2e9a",
        "grades": {"SEC101": 4},
    },
    "maria": {
        "full_name": "Мария Георгиева",
        "role": "student",
        "email": "maria.georgieva@students.example.bg",
        "phone": "+359 88 000 0002",
        "egn": "9913020002",
        "password_hash": "pbkdf2_sha256$600000$f3f27f6eb69de03b6599a11887382bdc$"
                         "4950584b98a201265a440450b94389122403abe95f808df4f82a2c699683ba8a",
        "grades": {"SEC101": 5},
    },
    "prof": {
        "full_name": "проф. Петя Димитрова",
        "role": "teacher",
        "email": "p.dimitrova@example.bg",
        "phone": "+359 88 000 0003",
        "egn": "7713030003",
        "password_hash": "pbkdf2_sha256$600000$819d7e201ae61bb096f2d4c42b2f6c13$"
                         "537955b8e0d87ef8a46f391c3ce1ac76d0a9029446dbe1287dfff4bc229aba46",
        "grades": {},
    },
}

_INITIAL_COURSES = {
    "SEC101": {"title": "Писане на сигурен код", "teacher": "prof", "students": ["ivan", "maria"]},
}

USERS = {}
COURSES = {}
HOMEWORK = []


def reset_data():
    """Възстановява началното състояние (ползва се от тестовете)."""
    global USERS, COURSES, HOMEWORK
    USERS = deepcopy(_INITIAL_USERS)
    COURSES = deepcopy(_INITIAL_COURSES)
    HOMEWORK = []


reset_data()


# ---------------------------------------------------------------- помощни функции
def _now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def verify_password(password, stored):
    """Проверява парола срещу запис „pbkdf2_sha256$итерации$сол$хеш“."""
    _algo, iterations, salt_hex, hash_hex = stored.split("$")
    calc = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"),
                               bytes.fromhex(salt_hex), int(iterations))
    return hmac.compare_digest(calc.hex(), hash_hex)


def issue_token(username):
    return _signer.dumps(username)


def current_user():
    auth = request.headers.get("Authorization", "")
    scheme, _, token = auth.partition(" ")
    if scheme.lower() != "bearer" or not token:
        return None
    try:
        username = _signer.loads(token, max_age=TOKEN_MAX_AGE)
    except BadData:
        return None
    if not isinstance(username, str) or username not in USERS:
        return None
    return {"sub": username, "role": USERS[username]["role"]}


def _audit(record):
    with open(AUDIT_LOG, "a", encoding="utf-8") as file:
        file.write(json.dumps(record) + "\n")


def _error(message, status):
    return jsonify(error=message), status


# ---------------------------------------------------------------- крайни точки
@app.post("/api/login")
def login():
    data = request.get_json(silent=True) or {}
    username = str(data.get("username", ""))
    password = str(data.get("password", ""))
    user = USERS.get(username)
    if user is None or not verify_password(password, user["password_hash"]):
        return _error("невалидно потребителско име или парола", 401)
    return jsonify(token=issue_token(username))


@app.get("/api/me")
def get_me():
    who = current_user()
    if who is None:
        return _error("необходим е вход", 401)
    user = USERS[who["sub"]]
    return jsonify(username=who["sub"], full_name=user["full_name"], role=user["role"],
                   email=user["email"], phone=user["phone"], grades=user["grades"])


@app.patch("/api/me")
def update_me():
    """Студентът може да смени имейла и телефона си."""
    who = current_user()
    if who is None:
        return _error("необходим е вход", 401)
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return _error("очаква се JSON обект", 400)
    contacts = {key: data[key] for key in ("email", "phone") if key in data}
    if any(not isinstance(value, str) for value in contacts.values()):
        return _error("имейлът и телефонът трябва да са текст", 400)
    USERS[who["sub"]].update(contacts)
    return jsonify(status="ok")


@app.get("/api/courses/<course>/students")
def course_students(course):
    """Списък на записаните в курса (вижда се от студенти и преподаватели)."""
    who = current_user()
    if who is None:
        return _error("необходим е вход", 401)
    if course not in COURSES:
        return _error("няма такъв курс", 404)
    return jsonify([
        {"username": name, "full_name": USERS[name]["full_name"]}
        for name in COURSES[course]["students"]
    ])


@app.post("/api/grades")
def set_grade():
    who = current_user()
    if who is None:
        return _error("необходим е вход", 401)
    if who["role"] != "teacher":
        return _error("само преподавател може да поставя оценки", 403)

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return _error("очаква се JSON обект", 400)
    student = data.get("student")
    course = data.get("course")
    grade = data.get("grade")

    if not isinstance(course, str) or course not in COURSES:
        return _error("няма такъв курс", 404)
    if COURSES[course]["teacher"] != who["sub"]:
        return _error("нямате право да оценявате в този курс", 403)
    if student not in COURSES[course]["students"]:
        return _error("няма такъв студент в курса", 404)
    if type(grade) is not int or not 2 <= grade <= 6:
        return _error("оценката трябва да е цяло число от 2 до 6", 400)

    old = USERS[student]["grades"].get(course)
    _audit({
        "timestamp": _now(), "event": "grade", "actor": who["sub"],
        "student": student, "course": course, "old": old, "new": grade,
        "comment": str(data.get("comment", "")),
    })
    USERS[student]["grades"][course] = grade
    return jsonify(status="ok", student=student, course=course, old=old, new=grade)


@app.post("/api/homework")
def submit_homework():
    """Студент предава домашна работа като текст."""
    who = current_user()
    if who is None:
        return _error("необходим е вход", 401)
    data = request.get_json(silent=True) or {}
    course = data.get("course")
    content = data.get("content")
    if course not in COURSES or who["sub"] not in COURSES[course]["students"]:
        return _error("не сте записани в този курс", 403)
    if not isinstance(content, str) or not content.strip():
        return _error("липсва съдържание", 400)
    HOMEWORK.append({"student": who["sub"], "course": course,
                     "content": content, "submitted_at": _now()})
    return jsonify(status="submitted", id=len(HOMEWORK)), 201
