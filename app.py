import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

# Define o caminho absoluto para o banco de dados
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, 'pontos.db')

def get_db_connection():
    conn = sqlite3.connect(DATABASE, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    # # Tabela de Vendedores
    # cursor.execute('''
    #     CREATE TABLE IF NOT EXISTS vendedores (
    #         matricula INTEGER PRIMARY KEY,
    #         nome TEXT NOT NULL
    #     )
    # ''')
    # # Tabela de Pontos dos Clientes
    # cursor.execute('''
    #     CREATE TABLE IF NOT EXISTS pontos (
    #         cpf TEXT PRIMARY KEY,
    #         nome_clientes TEXT NOT NULL,
    #         pontos_totais INTEGER DEFAULT 0
    #     )
    # ''')
    conn.commit()
    conn.close()
    print(f"--- BANCO DE DADOS INICIALIZADO EM: {DATABASE} ---")

def calcular_pontos(valor):
    try:
        valor = float(valor)
    except:
        return 0
    if valor < 10: return 0
    if valor <= 15: return 3
    if valor <= 25: return 6
    if valor <= 32: return 8
    if valor <= 50: return 10
    if valor <= 100: return 15
    return 20

@app.route('/cadastrar_vendedor', methods=['POST'])
def cadastrar_vendedor():
    data = request.get_json()
    if not data: return jsonify({'erro': 'Dados não recebidos'}), 400
    nome = data.get('nome')
    matricula = data.get('matricula')
    if not nome or not matricula: return jsonify({'erro': 'Nome e matrícula são obrigatórios'}), 400
    conn = get_db_connection()
    try:
        conn.execute("INSERT INTO vendedores (matricula, nome) VALUES (?, ?)", (int(matricula), nome))
        conn.commit()
        return jsonify({'mensagem': 'Vendedor cadastrado com sucesso!'}), 201
    except sqlite3.IntegrityError:
        return jsonify({'erro': 'Esta matrícula já está cadastrada.'}), 409
    except Exception as e:
        return jsonify({'erro': str(e)}), 500
    finally:
        conn.close()

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    matricula = data.get('matricula')
    if not matricula: return jsonify({'erro': 'Matrícula é obrigatória'}), 400
    conn = get_db_connection()
    vendedor = conn.execute("SELECT * FROM vendedores WHERE matricula = ?", (int(matricula),)).fetchone()
    conn.close()
    if vendedor:
        return jsonify({'mensagem': 'Login realizado!', 'nome': vendedor['nome']}), 200
    return jsonify({'erro': 'Vendedor não encontrado.'}), 401

@app.route('/consultar_pontos', methods=['GET'])
def consultar_pontos():
    cpf = request.args.get('cpf')
    if not cpf: return jsonify({'erro': 'CPF é obrigatório'}), 400
    conn = get_db_connection()
    cliente = conn.execute("SELECT nome_clientes, pontos_totais FROM pontos WHERE cpf = ?", (cpf,)).fetchone()
    conn.close()
    if cliente:
        return jsonify({'nome': cliente['nome_clientes'], 'pontos': cliente['pontos_totais']}), 200
    return jsonify({'erro': 'Cliente não encontrado no banco local.'}), 404

@app.route('/cadastrar_cliente_automatico', methods=['POST'])
def cadastrar_cliente_automatico():
    data = request.get_json()
    cpf = data.get('cpf')
    nome = data.get('nome')
    if not cpf or not nome: return jsonify({'erro': 'CPF e Nome são obrigatórios'}), 400
    conn = get_db_connection()
    try:
        conn.execute("INSERT INTO pontos (cpf, nome_clientes, pontos_totais) VALUES (?, ?, ?)", (cpf, nome, 0))
        conn.commit()
        return jsonify({'mensagem': 'Cliente cadastrado com sucesso!'}), 201
    except sqlite3.IntegrityError:
        return jsonify({'erro': 'Este CPF já está cadastrado.'}), 409
    except Exception as e:
        return jsonify({'erro': str(e)}), 500
    finally:
        conn.close()

@app.route('/abastecer_e_trocar', methods=['POST'])
def abastecer_e_trocar():
    data = request.get_json()
    cpf = data.get('cpf')
    valor_pago = data.get('valor_pago', 0)
    item_troca_value = int(data.get('item_troca', 0))
    matricula_vendedor = data.get('matricula_vendedor')
    if not cpf or not matricula_vendedor: return jsonify({'erro': 'Dados incompletos.'}), 400
    conn = get_db_connection()
    try:
        vendedor = conn.execute("SELECT * FROM vendedores WHERE matricula = ?", (int(matricula_vendedor),)).fetchone()
        if not vendedor: return jsonify({'erro': 'Vendedor não autorizado.'}), 403
        cliente = conn.execute("SELECT pontos_totais FROM pontos WHERE cpf = ?", (cpf,)).fetchone()
        if not cliente: return jsonify({'erro': 'Cliente não encontrado no banco.'}), 404
        saldo_atual = cliente['pontos_totais']
        pontos_ganhos = calcular_pontos(valor_pago)
        novo_saldo = saldo_atual + pontos_ganhos
        if item_troca_value > 0:
            if novo_saldo < item_troca_value:
                return jsonify({'erro': 'Saldo insuficiente para troca.'}), 400
            novo_saldo -= item_troca_value
        conn.execute("UPDATE pontos SET pontos_totais = ? WHERE cpf = ?", (novo_saldo, cpf))
        conn.commit()
        return jsonify({'mensagem': 'Sucesso!', 'pontos_ganhos': pontos_ganhos, 'saldo_final': novo_saldo}), 200
    except Exception as e:
        return jsonify({'erro': str(e)}), 500
    finally:
        conn.close()

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5000)