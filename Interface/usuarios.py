import PySimpleGUI as sg
import psycopg2

# ---------- CONEXÃO ----------
def conectar():
    return psycopg2.connect(
        dbname="cadastro_zoraidefestas",
        user="cadastro_usuario",
        password="12345",
        host="localhost",
        port="5432"
    )

# ---------- LISTAR USUÁRIOS ----------
def usuarios():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, endereco, termos FROM usuarios ORDER BY id")
    dados = cursor.fetchall()
    cursor.close()
    conn.close()
    return dados

# ---------- INTERFACE ----------
sg.theme('DarkBlue3')

headings = ['ID', 'Nome', 'endereco', 'Termos']

layout = [
    [sg.Text('Usuários Cadastrados', font=('Helvetica', 16), justification='center', expand_x=True)],
    [sg.Table(
        values=usuarios(),
        headings=headings,
        auto_size_columns=True,
        justification='center',
        num_rows=10,
        key='-TABELA-'
    )],
    [sg.Button('Atualizar'), sg.Button('Fechar')]
]

janela = sg.Window('Lista de Usuários', layout, finalize=True)

while True:
    evento, _ = janela.read()

    if evento in (sg.WINDOW_CLOSED, 'Fechar'):
        break

    if evento == 'Atualizar':
        janela['-TABELA-'].update(values=usuarios())

janela.close()
