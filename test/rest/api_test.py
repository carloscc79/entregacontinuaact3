import http.client
import os
import unittest
from urllib.request import urlopen
from urllib.error import HTTPError

import pytest

BASE_URL = os.environ.get("BASE_URL")
DEFAULT_TIMEOUT = 2  # in secs


@pytest.mark.api
class TestApi(unittest.TestCase):
    def setUp(self):
        # Verifica la configuración de la URL base
        self.assertIsNotNone(BASE_URL, "URL no configurada")
        self.assertTrue(len(BASE_URL) > 8, "URL no configurada")

    # --- 🟢 CASOS DE ÉXITO (HTTP 200 OK) ---

    def test_api_add_success(self):
        """Prueba de éxito para GET /calc/add/2/2."""
        url = f"{BASE_URL}/calc/add/2/2"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(response.status, http.client.OK)
        self.assertEqual(response.read().decode('utf-8'), "4.0")

    def test_api_substract_success(self):
        """Prueba de éxito para GET /calc/substract/5/3."""
        url = f"{BASE_URL}/calc/substract/5/3"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(response.status, http.client.OK)
        self.assertEqual(response.read().decode('utf-8'), "2.0")

    def test_api_multiply_success(self):
        """Prueba de éxito para GET /calc/multiply/3/4."""
        url = f"{BASE_URL}/calc/multiply/3/4"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(response.status, http.client.OK)
        self.assertEqual(response.read().decode('utf-8'), "12.0")

    def test_api_divide_success(self):
        """Prueba de éxito para GET /calc/divide/10/5."""
        url = f"{BASE_URL}/calc/divide/10/5"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(response.status, http.client.OK)
        self.assertEqual(response.read().decode('utf-8'), "2.0")

    def test_api_power_success(self):
        """Prueba de éxito para GET /calc/power/2/3."""
        url = f"{BASE_URL}/calc/power/2/3"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(response.status, http.client.OK)
        self.assertEqual(response.read().decode('utf-8'), "8.0")

    def test_api_sqrt_success(self):
        """Prueba de éxito para GET /calc/sqrt/9."""
        url = f"{BASE_URL}/calc/sqrt/9"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(response.status, http.client.OK)
        self.assertEqual(response.read().decode('utf-8'), "3.0")

    def test_api_log10_success(self):
        """Prueba de éxito para GET /calc/log10/100."""
        url = f"{BASE_URL}/calc/log10/100"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(response.status, http.client.OK)
        self.assertEqual(response.read().decode('utf-8'), "2.0")

    # --- 🔴 CASOS DE FALLO (HTTP 400 Bad Request) ---
    
    # Pruebas de tipo (operandos no numéricos)
    def test_api_add_bad_request_non_numeric(self):
        """Prueba de fallo para GET /calc/add/a/b (Error de tipo)."""
        url = f"{BASE_URL}/calc/add/a/b"
        with self.assertRaises(HTTPError) as cm:
            urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(cm.exception.code, http.client.BAD_REQUEST)

    def test_api_substract_bad_request_non_numeric(self):
        """Prueba de fallo para GET /calc/substract/5/x (Error de tipo)."""
        url = f"{BASE_URL}/calc/substract/5/x"
        with self.assertRaises(HTTPError) as cm:
            urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(cm.exception.code, http.client.BAD_REQUEST)

    def test_api_multiply_bad_request_non_numeric(self):
        """Prueba de fallo para GET /calc/multiply/x/y (Error de tipo)."""
        url = f"{BASE_URL}/calc/multiply/x/y"
        with self.assertRaises(HTTPError) as cm:
            urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(cm.exception.code, http.client.BAD_REQUEST)

    def test_api_power_bad_request_non_numeric(self):
        """Prueba de fallo para GET /calc/power/a/b (Error de tipo)."""
        url = f"{BASE_URL}/calc/power/a/b"
        with self.assertRaises(HTTPError) as cm:
            urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(cm.exception.code, http.client.BAD_REQUEST)
        
    def test_api_sqrt_bad_request_non_numeric(self):
        """Prueba de fallo para GET /calc/sqrt/x (Error de tipo)."""
        url = f"{BASE_URL}/calc/sqrt/x"
        with self.assertRaises(HTTPError) as cm:
            urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(cm.exception.code, http.client.BAD_REQUEST)
        
    def test_api_log10_bad_request_non_numeric(self):
        """Prueba de fallo para GET /calc/log10/x (Error de tipo)."""
        url = f"{BASE_URL}/calc/log10/x"
        with self.assertRaises(HTTPError) as cm:
            urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(cm.exception.code, http.client.BAD_REQUEST)


    # Pruebas de valor (errores matemáticos)
    def test_api_divide_bad_request_zero(self):
        """Prueba de fallo para GET /calc/divide/1/0 (División por cero)."""
        url = f"{BASE_URL}/calc/divide/1/0"
        with self.assertRaises(HTTPError) as cm:
            urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(cm.exception.code, http.client.BAD_REQUEST)

    def test_api_sqrt_bad_request_negative(self):
        """Prueba de fallo para GET /calc/sqrt/-4 (Raíz cuadrada de negativo)."""
        url = f"{BASE_URL}/calc/sqrt/-4"
        with self.assertRaises(HTTPError) as cm:
            urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(cm.exception.code, http.client.BAD_REQUEST)

    def test_api_log10_bad_request_zero(self):
        """Prueba de fallo para GET /calc/log10/0 (Logaritmo de cero)."""
        url = f"{BASE_URL}/calc/log10/0"
        with self.assertRaises(HTTPError) as cm:
            urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(cm.exception.code, http.client.BAD_REQUEST)

    def test_api_log10_bad_request_negative(self):
        """Prueba de fallo para GET /calc/log10/-1 (Logaritmo de negativo)."""
        url = f"{BASE_URL}/calc/log10/-1"
        with self.assertRaises(HTTPError) as cm:
            urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(cm.exception.code, http.client.BAD_REQUEST)