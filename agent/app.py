
import sqlite3

DATABASE = "laboratorio.db"


def conectar_banco():
    return sqlite3.connect(DATABASE)


def criar_tabela():
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL
        )
    """)

    cursor.execute("""
        INSERT OR IGNORE INTO usuarios (id, username, password)
        VALUES (1, 'admin', 'senha123')
    """)

    conexao.commit()
    conexao.close()


def autenticar(username, password):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    query = """
        SELECT 1 FROM usuarios
        WHERE username = ? AND password = ?
        LIMIT 1
    """

    try:
        cursor.execute(query, (username, password))
        usuario = cursor.fetchone()
    finally:
        conexao.close()

    return usuario is not None


def main():
    criar_tabela()

    print("=== Laboratório de SQL Injection ===")

    username = input("Usuário: ")
    password = input("Senha: ")

    if autenticar(username, password):
        print("\n[+] Login realizado com sucesso!")
    else:
        print("\n[-] Credenciais inválidas.")


if __name__ == "__main__":
    main()
