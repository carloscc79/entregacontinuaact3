import http.client

from flask import Flask

from app import util
from app.calc import Calculator

CALCULATOR = Calculator()
api_application = Flask(__name__)
HEADERS = {"Content-Type": "text/plain", "Access-Control-Allow-Origin": "*"}


@api_application.route("/")
def hello():
    return "Hello from The Calculator!\n"


# --- Operaciones Binarias (dos operandos) ---

@api_application.route("/calc/add/<op_1>/<op_2>", methods=["GET"])
def add(op_1, op_2):
    try:
        num_1, num_2 = util.convert_to_number(op_1), util.convert_to_number(op_2)
        return ("{:.1f}".format(CALCULATOR.add(num_1, num_2)), http.client.OK, HEADERS)
    except (TypeError, ValueError) as e:
        # Captura TypeError (no numérico)
        return (str(e), http.client.BAD_REQUEST, HEADERS)


@api_application.route("/calc/substract/<op_1>/<op_2>", methods=["GET"])
def substract(op_1, op_2):
    try:
        num_1, num_2 = util.convert_to_number(op_1), util.convert_to_number(op_2)
        return ("{:.1f}".format(CALCULATOR.substract(num_1, num_2)), http.client.OK, HEADERS)
    except (TypeError, ValueError) as e:
        # Captura TypeError (no numérico)
        return (str(e), http.client.BAD_REQUEST, HEADERS)


@api_application.route("/calc/multiply/<op_1>/<op_2>", methods=["GET"])
def multiply(op_1, op_2):
    try:
        num_1, num_2 = util.convert_to_number(op_1), util.convert_to_number(op_2)
        # Nota: La excepción InvalidPermissions se maneja fuera de esta ruta si es un error 500,
        # pero para errores de tipo/valor, usamos 400.
        return ("{:.1f}".format(CALCULATOR.multiply(num_1, num_2)), http.client.OK, HEADERS)
    except (TypeError, ValueError) as e:
        # Captura TypeError (no numérico)
        return (str(e), http.client.BAD_REQUEST, HEADERS)


@api_application.route("/calc/divide/<op_1>/<op_2>", methods=["GET"])
def divide(op_1, op_2):
    try:
        num_1, num_2 = util.convert_to_number(op_1), util.convert_to_number(op_2)
        return ("{:.1f}".format(CALCULATOR.divide(num_1, num_2)), http.client.OK, HEADERS)
    except (TypeError, ValueError) as e:
        # Captura TypeError (división por cero, no numérico)
        return (str(e), http.client.BAD_REQUEST, HEADERS)


@api_application.route("/calc/power/<op_1>/<op_2>", methods=["GET"])
def power(op_1, op_2):
    try:
        num_1, num_2 = util.convert_to_number(op_1), util.convert_to_number(op_2)
        return ("{:.1f}".format(CALCULATOR.power(num_1, num_2)), http.client.OK, HEADERS)
    except (TypeError, ValueError) as e:
        # Captura TypeError (no numérico)
        return (str(e), http.client.BAD_REQUEST, HEADERS)


# --- Operaciones Unarias (un operando) ---

@api_application.route("/calc/sqrt/<op_1>", methods=["GET"])
def sqrt(op_1):
    try:
        num_1 = util.convert_to_number(op_1)
        return ("{:.1f}".format(CALCULATOR.sqrt(num_1)), http.client.OK, HEADERS)
    except (TypeError, ValueError) as e:
        # Captura TypeError (no numérico) y ValueError (raíz de negativo)
        return (str(e), http.client.BAD_REQUEST, HEADERS)


@api_application.route("/calc/log10/<op_1>", methods=["GET"])
def log10(op_1):
    try:
        num_1 = util.convert_to_number(op_1)
        return ("{:.1f}".format(CALCULATOR.log10(num_1)), http.client.OK, HEADERS)
    except (TypeError, ValueError) as e:
        # Captura TypeError (no numérico) y ValueError (log de <= 0)
        return (str(e), http.client.BAD_REQUEST, HEADERS)