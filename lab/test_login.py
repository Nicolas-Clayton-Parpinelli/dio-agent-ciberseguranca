"""Teste de regressão do login de laboratório, com banco temporário e dados falsos."""
import os
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

# O app.py fica na pasta agent/
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "agent"))

from app import fazer_login


class LoginTest(unittest.TestCase):
    def setUp(self):
        self.pasta_original = os.getcwd()
        self.pasta = tempfile.TemporaryDirectory()
        os.chdir(self.pasta.name)
        conexao = sqlite3.connect("banco_de_dados.db")
        conexao.execute("CREATE TABLE usuarios (username TEXT, password TEXT)")
        conexao.execute("INSERT INTO usuarios VALUES ('aluno', 'senha-de-teste')")
        conexao.commit()
        conexao.close()

    def tearDown(self):
        os.chdir(self.pasta_original)
        self.pasta.cleanup()

    def test_senha_correta_entra(self):
        self.assertEqual(fazer_login("aluno", "senha-de-teste"), "Acesso Permitido!")

    def test_senha_errada_nao_entra(self):
        self.assertEqual(fazer_login("aluno", "errada"), "Acesso Negado.")

    def test_injecao_na_senha_nao_entra(self):
        self.assertEqual(fazer_login("aluno", "' OR '1'='1"), "Acesso Negado.")

    def test_injecao_no_usuario_nao_entra(self):
        self.assertEqual(fazer_login("aluno' --", "errada"), "Acesso Negado.")


if __name__ == "__main__":
    unittest.main()
