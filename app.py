import sqlite3

# Conecta a um banco de exemplo (cria se não existir)
conn = sqlite3.connect("usuarios.db")
cursor = conn.cursor()

# Cria tabela de exemplo
cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY,
    usuario TEXT,
    senha TEXT
)
""")
conn.commit()

# Insere um usuário fixo para teste (apenas lab)
cursor.execute("INSERT INTO usuarios (usuario, senha) VALUES ('admin', 'senha123')")
conn.commit()

# --- CORRIGIDO: usa parâmetros (placeholders) ---
usuario_digitado = input("Usuário: ")
senha_digitada = input("Senha: ")

consulta = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
print("Consulta (template):", consulta)
print("Parâmetros:", (usuario_digitado, senha_digitada))

cursor.execute(consulta, (usuario_digitado, senha_digitada))
resultado = cursor.fetchall()

if resultado:
    print("Login bem-sucedido!")
else:
    print("Usuário ou senha inválidos.")

conn.close()
