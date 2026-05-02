import sqlite3
import os

# --- CONFIGURAÇÃO DO BANCO DE DADOS --- #
# Garante que o main.py use o MESMO banco de dados que o app.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, 'pontos.db')

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

# --- TABELAS DE PREÇOS E PONTOS --- #
precos_troca = {'1': 20, '2': 30, '3': 50, '4': 100}
itens_troca = {'1': 'Aditivo', '2': 'Lubrificante', '3': 'Lavagem', '4': '5L de combustível'}

# --- FUNÇÕES AUXILIARES --- #
def calcular_pontos(valor):
    if valor < 10: return 0
    if valor <= 15: return 3
    if valor <= 25: return 6
    if valor <= 32: return 8
    if valor <= 50: return 10
    if valor <= 100: return 15
    return 20

# --- FUNÇÕES PRINCIPAIS --- #
def cadastrar_vendedor():
    print("\n--- CADASTRO DE VENDEDOR ---")
    try:
        matricula = int(input('Digite a matrícula do vendedor: '))
        nome = input('Digite o nome do vendedor: ')
        
        with get_db_connection() as conn:
            conn.execute("INSERT INTO vendedores (matricula, nome) VALUES (?, ?)", (matricula, nome))
            conn.commit()
        print('Vendedor cadastrado com sucesso!')
    except sqlite3.IntegrityError:
        print('ERRO: Esta matrícula já existe no sistema.')
    except ValueError:
        print('ERRO: A matrícula deve ser um número inteiro.')

def cadastrar_cliente():
    print("\n--- CADASTRO DE CLIENTE ---")
    try:
        cpf = input('Digite o CPF do cliente: ')
        nome = input('Digite o nome do cliente: ')
        pontos = int(input('Digite os pontos iniciais: '))
        
        with get_db_connection() as conn:
            conn.execute("INSERT INTO pontos (cpf, nome_clientes, pontos_totais) VALUES (?, ?, ?)", (cpf, nome, pontos))
            conn.commit()
        print('Cliente cadastrado com sucesso!')
    except sqlite3.IntegrityError:
        print('ERRO: Este CPF já está cadastrado.')
    except ValueError:
        print('ERRO: Pontos iniciais devem ser um número.')

def consultar_pontos():
    print("\n--- CONSULTA DE PONTOS ---")
    cpf = input('Digite o CPF para consulta: ')
    with get_db_connection() as conn:
        res = conn.execute("SELECT nome_clientes, pontos_totais FROM pontos WHERE cpf = ?", (cpf,)).fetchone()
        if res:
            print(f'Cliente: {res["nome_clientes"]} | Saldo: {res["pontos_totais"]} pontos')
        else:
            print('Cliente não encontrado.')

def abastecer_e_trocar():
    print("\n--- ABASTECIMENTO E TROCA ---")
    try:
        mat = int(input('Matrícula do Vendedor: '))
        
        with get_db_connection() as conn:
            # Verifica Vendedor
            vendedor = conn.execute("SELECT nome FROM vendedores WHERE matricula = ?", (mat,)).fetchone()
            if not vendedor:
                print('Vendedor não encontrado!')
                return

            print(f'Vendedor Logado: {vendedor["nome"]}')
            cpf = input('CPF do Cliente: ')
            
            # Verifica Cliente
            cliente = conn.execute("SELECT pontos_totais FROM pontos WHERE cpf = ?", (cpf,)).fetchone()
            if not cliente:
                print('Cliente não encontrado!')
                return

            # Processo de Abastecimento
            valor = float(input('Valor pago: R$ '))
            ganhou = calcular_pontos(valor)
            saldo = cliente["pontos_totais"] + ganhou
            print(f'Ganhou {ganhou} pontos. Saldo atual: {saldo}')

            # Menu de Troca
            print("\n--- DESEJA TROCAR PONTOS? ---")
            print("1 - Aditivo (20 pts) | 2 - Lubrificante (30 pts)")
            print("3 - Lavagem (50 pts) | 4 - 5L Combustível (100 pts)")
            print("5 - Não trocar")
            
            opcao_troca = input("Escolha: ")
            
            if opcao_troca in precos_troca:
                custo = precos_troca[opcao_troca]
                if saldo >= custo:
                    saldo -= custo
                    print(f'Troca realizada: {itens_troca[opcao_troca]}! Saldo final: {saldo}')
                else:
                    print('Pontos insuficientes para essa troca.')
            
            # Salva tudo no final
            conn.execute("UPDATE pontos SET pontos_totais = ? WHERE cpf = ?", (saldo, cpf))
            conn.commit()
            print("Operação finalizada e salva no banco de dados.")
    except ValueError:
        print("ERRO: Entrada de dados inválida.")

# --- MENU PRINCIPAL --- #
def menu():
    print('\n' + '='*30)
    print('SISTEMA SCORE+ (CONSOLE)')
    print('='*30)
    
    while True:
        print('\n1 - Cadastrar Vendedor')
        print('2 - Cadastrar Cliente')
        print('3 - Consultar Pontos')
        print('4 - Abastecer e Trocar')
        print('5 - Sair')

        opcao = input('\nEscolha uma opção: ')

        if opcao == '1':
            cadastrar_vendedor()
        elif opcao == '2':
            cadastrar_cliente()
        elif opcao == '3':
            consultar_pontos()
        elif opcao == '4':
            abastecer_e_trocar()
        elif opcao == '5':
            print('Saindo do console...')
            break
        else:
            print('Opção inválida!')

if __name__ == '__main__':
    menu()
