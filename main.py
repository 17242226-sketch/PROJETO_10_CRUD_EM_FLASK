from flask import Flask, make_response, jsonify, request

app = Flask(__name__)

# Banco de dados simulado em memória (começa totalmente vazio)
banco_dados_carros = []

# Variável para controlar o auto-incremento dos IDs
proximo_id = 1


# ==========================================
# 1. GET - Listar todos os carros (R)
#    Rota mudada para a página inicial
# ==========================================
@app.route('/', methods=['GET'])
def listar_carros():
    return make_response(
        jsonify(
            mensagem="Lista de carros obtida.",
            carros=banco_dados_carros
        )
    )


# ==========================================
# 2. POST - Adicionar um carro (C)
#    Rota mudada para a página inicial
# ==========================================
@app.route('/', methods=['POST'])
def adicionar_carro():
    global proximo_id
    corpo = request.json
    
    novo_carro = {
        'id': proximo_id,
        'marca': corpo.get('marca'),
        'modelo': corpo.get('modelo'),
        'ano': corpo.get('ano')
    }
    
    banco_dados_carros.append(novo_carro)
    proximo_id += 1
    
    return make_response(
        jsonify(
            mensagem="Carro adicionado com sucesso!",
            carro=novo_carro
        ), 201
    )


# ==========================================
# 3. PUT - Atualizar um carro existente (U)
#    Rota: http://127.0.0.1:5000/<id>
# ==========================================
@app.route('/<int:id>', methods=['PUT'])
def atualizar_carro(id):
    corpo_atualizado = request.json
    
    for carro in banco_dados_carros:
        if carro['id'] == id:
            carro['marca'] = corpo_atualizado.get('marca', carro['marca'])
            carro['modelo'] = corpo_atualizado.get('modelo', carro['modelo'])
            carro['ano'] = corpo_atualizado.get('ano', carro['ano'])
            
            return make_response(
                jsonify(
                    mensagem=f"Carro com ID {id} atualizado com sucesso!",
                    carro_atualizado=carro
                )
            )
            
    return make_response(jsonify(mensagem="Carro não encontrado."), 404)


# ==========================================
# 4. DELETE - Remover um carro (D)
#    Rota: http://127.0.0.1:5000/<id>
# ==========================================
@app.route('/<int:id>', methods=['DELETE'])
def deletar_carro(id):
    global banco_dados_carros
    
    antes = len(banco_dados_carros)
    banco_dados_carros = [carro for carro in banco_dados_carros if carro['id'] != id]
    depois = len(banco_dados_carros)
    
    if depois < antes:
        return make_response(
            jsonify(mensagem=f"Carro com ID {id} removido com sucesso!")
        )
        
    return make_response(jsonify(mensagem="Carro não encontrado."), 404)


if __name__ == '__main__':
    app.run(debug=True)