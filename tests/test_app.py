import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from agent import app


class PasswordHashTests(unittest.TestCase):
    def test_hash_is_salted_and_verifies_only_matching_password(self):
        first_hash = app.gerar_hash_senha("senha de teste")
        second_hash = app.gerar_hash_senha("senha de teste")

        self.assertNotEqual(first_hash, second_hash)
        self.assertNotIn("senha de teste", first_hash)
        self.assertTrue(app.verificar_senha("senha de teste", first_hash))
        self.assertFalse(app.verificar_senha("senha errada", first_hash))
        self.assertFalse(app.verificar_senha("senha de teste", "formato-invalido"))

    def test_login_verifies_password_hash_from_database(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "banco_de_dados.db"
            with sqlite3.connect(db_path) as connection:
                connection.execute(
                    "CREATE TABLE usuarios (username TEXT, password TEXT)"
                )
                connection.execute(
                    "INSERT INTO usuarios VALUES (?, ?)",
                    ("alice", app.gerar_hash_senha("senha correta")),
                )

            with patch.object(app, "DB_PATH", str(db_path)):
                self.assertEqual(
                    app.fazer_login("alice", "senha correta"), "Acesso Permitido!"
                )
                self.assertEqual(
                    app.fazer_login("alice", "senha errada"), "Acesso Negado."
                )
                self.assertEqual(
                    app.fazer_login("' OR '1'='1", "qualquer"), "Acesso Negado."
                )

    def test_migration_hashes_legacy_passwords_and_skips_existing_hashes(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "banco_de_dados.db"
            existing_hash = app.gerar_hash_senha("já protegida")
            with sqlite3.connect(db_path) as connection:
                connection.execute(
                    "CREATE TABLE usuarios (username TEXT, password TEXT)"
                )
                connection.executemany(
                    "INSERT INTO usuarios VALUES (?, ?)",
                    [("alice", "legada"), ("bob", existing_hash)],
                )

            app.migrar_senhas_legadas(str(db_path))

            with sqlite3.connect(db_path) as connection:
                stored = dict(connection.execute("SELECT username, password FROM usuarios"))

            self.assertTrue(app.verificar_senha("legada", stored["alice"]))
            self.assertEqual(stored["bob"], existing_hash)


if __name__ == "__main__":
    unittest.main()
