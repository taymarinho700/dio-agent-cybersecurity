import sqlite3


def init_db():
    conn = sqlite3.connect("lab_users.db")
    cursor = conn.cursor()
    cursor.execute(
        "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)"
    )
    cursor.execute(
        "INSERT OR IGNORE INTO users (id, username, password) VALUES (1, 'admin', 'segredo123')"
    )
    conn.commit()
    conn.close()


def login(username, password):
    conn = sqlite3.connect("lab_users.db")
    cursor = conn.cursor()

    # Consulta parametrizada para mitigar SQL Injection
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (username, password))
    user = cursor.fetchone()

    conn.close()
    return user is not None


if __name__ == "__main__":
    init_db()
    user_input = input("Usuário: ")
    pass_input = input("Senha: ")
    if login(user_input, pass_input):
        print("Login realizado com sucesso!")
    else:
        print("Credenciais inválidas.")
