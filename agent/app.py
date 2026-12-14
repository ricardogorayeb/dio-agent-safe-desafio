import hashlib
import hmac
import secrets
import sqlite3
from contextlib import closing


DB_PATH = "banco_de_dados.db"
PBKDF2_ITERATIONS = 600_000
SALT_BYTES = 16
HASH_BYTES = 32
HASH_SCHEME = "pbkdf2_sha256"


def gerar_hash_senha(senha):
    """Gera um hash PBKDF2-SHA256 com salt aleatório para armazenar no banco."""
    if not isinstance(senha, str):
        raise TypeError("A senha deve ser uma string.")

    salt = secrets.token_bytes(SALT_BYTES)
    derivado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, PBKDF2_ITERATIONS, dklen=HASH_BYTES
    )
    return f"{HASH_SCHEME}${PBKDF2_ITERATIONS}${salt.hex()}${derivado.hex()}"


def verificar_senha(senha, hash_armazenado):
    """Verifica a senha com comparação em tempo constante."""
    if not isinstance(senha, str) or not isinstance(hash_armazenado, str):
        return False

    try:
        esquema, iteracoes_texto, salt_hex, derivado_hex = hash_armazenado.split("$")
        if esquema != HASH_SCHEME or int(iteracoes_texto) != PBKDF2_ITERATIONS:
            return False
        salt = bytes.fromhex(salt_hex)
        esperado = bytes.fromhex(derivado_hex)
    except (ValueError, TypeError):
        return False

    if len(salt) != SALT_BYTES or len(esperado) != HASH_BYTES:
        return False

    derivado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, PBKDF2_ITERATIONS, dklen=HASH_BYTES
    )
    return hmac.compare_digest(derivado, esperado)


def _eh_hash_senha(valor):
    if not isinstance(valor, str):
        return False
    try:
        esquema, iteracoes_texto, salt_hex, derivado_hex = valor.split("$")
        salt = bytes.fromhex(salt_hex)
        derivado = bytes.fromhex(derivado_hex)
        return (
            esquema == HASH_SCHEME
            and int(iteracoes_texto) == PBKDF2_ITERATIONS
            and len(salt) == SALT_BYTES
            and len(derivado) == HASH_BYTES
        )
    except (ValueError, TypeError):
        return False


def migrar_senhas_legadas(db_path=DB_PATH):
    """Converte para hash as senhas em texto puro já existentes."""
    with closing(sqlite3.connect(db_path)) as conexao:
        with conexao:
            registros = conexao.execute(
                "SELECT rowid, password FROM usuarios"
            ).fetchall()
            for rowid, senha in registros:
                if _eh_hash_senha(senha):
                    continue
                if not isinstance(senha, str):
                    raise ValueError("Foi encontrada uma senha legada inválida.")
                conexao.execute(
                    "UPDATE usuarios SET password = ? WHERE rowid = ?",
                    (gerar_hash_senha(senha), rowid),
                )


def fazer_login(usuario, senha):
    with closing(sqlite3.connect(DB_PATH)) as conexao:
        registro = conexao.execute(
            "SELECT password FROM usuarios WHERE username = ? LIMIT 1", (usuario,)
        ).fetchone()

    if registro and verificar_senha(senha, registro[0]):
        return "Acesso Permitido!"
    return "Acesso Negado."


