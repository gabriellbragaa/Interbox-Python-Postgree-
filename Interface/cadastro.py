import PySimpleGUI as sg
import psycopg2

def conectar():
    return psycopg2.connect(
        dbname="cadastro_zoraidefestas",
        user="cadastro_usuario",
        password="12345",
        host="localhost",
        port="5432"
    )
def salvar_usuario(nome, endereço, senha, termos):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO usuarios (nome, endereço, senha, termos)
        VALUES (%s, %s, %s, %s)
    """, (nome, endereço, senha, termos))
    conn.commit()
    cursor.close()
    conn.close()

sg.theme('DarkBlue3')

layout = [
    [sg.Text('Cadastro Zoraide Festas', font=('Helvetica', 16), justification='center', expand_x=True)],
    [sg.Text('Nome:', size=(15, 1)), sg.InputText(key='nome')],
    [sg.Text('endereço:', size=(15, 1)), sg.InputText(key='endereço')],
    [sg.Text('Senha:', size=(15, 1)), sg.InputText(key='senha', password_char='*')],
    [sg.Checkbox('Salvar login', key='termos')],
    [sg.Button('Cadastrar', size=(10, 1)), sg.Button('Cancelar', size=(10, 1))]
]

janela = sg.Window('Tela de Cadastro', layout)

while True:
    eventos, valores = janela.read()

    if eventos == sg.WINDOW_CLOSED or eventos == 'Cancelar':
        break

    if eventos == 'Cadastrar':
        nome = valores['nome']
        endereço = valores['endereço']
        senha = valores['senha']
        termos= valores['termos']

       # Validação básica
        if not nome or not endereço or not senha:
            sg.popup_error('Preencha todos os campos!')
            continue

        try:
            salvar_usuario(nome, endereço, senha, termos)
            sg.popup('Cadastro realizado com sucesso!')

            # Limpar campos
            janela['nome'].update('')
            janela['endereço'].update('')
            janela['senha'].update('')
            janela['termos'].update(False)

        except psycopg2.errors.UniqueViolation:
            sg.popup_error('Este endereço já está cadastrado!')
        except Exception as e:
            sg.popup_error(f'Erro ao salvar no banco:\n{e}')

janela.close()