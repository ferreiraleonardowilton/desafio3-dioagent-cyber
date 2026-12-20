import base64
import binascii
import hashlib
import hmac
import secrets
import sqlite3


PBKDF2_ITERATIONS = 600_000
SALT_SIZE = 16
HASH_SIZE = 32


def gerar_hash_senha(senha):
    """Gera um hash PBKDF2-SHA256 para armazenar no campo password."""
    if not isinstance(senha, str):
        raise TypeError("A senha deve ser uma string.")

    salt = secrets.token_bytes(SALT_SIZE)
    digest = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, PBKDF2_ITERATIONS, dklen=HASH_SIZE
    )
    salt_text = base64.urlsafe_b64encode(salt).decode("ascii")
    digest_text = base64.urlsafe_b64encode(digest).decode("ascii")
    return f"pbkdf2_sha256${PBKDF2_ITERATIONS}${salt_text}${digest_text}"


def verificar_hash_senha(senha, hash_armazenado):
    """Verifica o hash sem comparação direta nem exposição do segredo."""
    if not isinstance(senha, str) or not isinstance(hash_armazenado, str):
        return False

    try:
        algoritmo, iteracoes, salt_text, digest_text = hash_armazenado.split("$")
        if algoritmo != "pbkdf2_sha256" or iteracoes != str(PBKDF2_ITERATIONS):
            return False
        salt = base64.b64decode(salt_text, altchars=b"-_", validate=True)
        digest_armazenado = base64.b64decode(
            digest_text, altchars=b"-_", validate=True
        )
    except (ValueError, binascii.Error):
        return False

    if len(salt) != SALT_SIZE or len(digest_armazenado) != HASH_SIZE:
        return False

    digest_calculado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, PBKDF2_ITERATIONS, dklen=HASH_SIZE
    )
    return hmac.compare_digest(digest_calculado, digest_armazenado)


def fazer_login(usuario, senha):
    """Verifica credenciais usando consulta parametrizada e hash de senha."""
    conexao = sqlite3.connect("banco_de_dados.db")
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT password FROM usuarios WHERE username = ? LIMIT 1",
            (usuario,),
        )
        resultado = cursor.fetchone()
    finally:
        conexao.close()

    if resultado and verificar_hash_senha(senha, resultado[0]):
        return "Acesso Permitido!"
    return "Acesso Negado!"
