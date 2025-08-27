import sqlite3

def criar_banco():
    conn = sqlite3.connect("chamada.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chamada (
            id INTEGER PRIMARY KEY AUTOINCREMENT, 
            aluno TEXT NOT NULL,
            dia_semana TEXT NOT NULL, 
            presente INTEGER NOT NULL 
        )
    """)
    conn.commit()
    conn.close()

def salvar_presenca(presenca):
    conn = sqlite3.connect("chamada.db")
    cursor = conn.cursor()
    for aluno, dias in presenca.items():
        for dia, presente in dias.items():
            cursor.execute("INSERT INTO chamada (aluno, dia_semana, presente) VALUES(?, ?, ?)",
                            (aluno, dia, presente))
    conn.commit()
    conn.close()


