import unittest
from app import app

class TestAgendamento(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_pagina_inicial(self):
        resposta = self.client.get("/")
        self.assertEqual(resposta.status_code, 200)

    def test_consulta_agendamentos(self):
        resposta = self.client.get("/agendamentos")
        self.assertEqual(resposta.status_code, 200)

if __name__ == "__main__":
    unittest.main()
