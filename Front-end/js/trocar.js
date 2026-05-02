let saldoAtual = 0;

// Lógica de pontos baseada no seu código Python
function calcularPontos(valor) {
    if (valor < 10) return 0;
    if (valor <= 15) return 3;
    if (valor <= 25) return 6;
    if (valor <= 32) return 8;
    if (valor <= 50) return 10;
    if (valor <= 100) return 15;
    return 20;
}

function calcularPontosGanhos() {
    const valorInput = document.getElementById('valor-pago').value;
    const valor = parseFloat(valorInput) || 0;
    const ganhos = calcularPontos(valor);
    const total = saldoAtual + ganhos;

    document.getElementById('pontos-ganhos').innerText = ganhos;
    document.getElementById('saldo-total').innerText = total;
}

async function finalizarOperacao() {
    const cpf = document.getElementById('cpf-troca').value;
    const valorInput = document.getElementById('valor-pago').value;
    const itemSelecionado = document.querySelector('input[name="item"]:checked');
    const matriculaVendedor = localStorage.getItem('vendedor_matricula');
    
    if (!cpf) {
        alert("Por favor, insira o CPF do cliente.");
        return;
    }

    const dados = {
        cpf: cpf,
        valor_pago: parseFloat(valorInput) || 0,
        item_troca: itemSelecionado.value,
        matricula_vendedor: matriculaVendedor
    };

    try {
        const response = await fetch('http://127.0.0.1:5000/abastecer_e_trocar', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(dados)
        });

        const resultado = await response.json();

        if (response.ok) {
            alert(`Operação realizada com sucesso!\nSaldo Final: ${resultado.saldo_final}`);
            window.location.href = 'entrarPontosC.html';
        } else {
            alert(`Erro: ${resultado.erro}`);
        }
    } catch (error) {
        console.error('Erro na requisição:', error);
        alert("Erro ao conectar com o servidor Python.");
    }
}

// Função para buscar o saldo do cliente assim que o CPF for digitado (opcional)
document.getElementById('cpf-troca').addEventListener('blur', async () => {
    const cpf = document.getElementById('cpf-troca').value;
    if (cpf) {
        try {
            const response = await fetch(`http://127.0.0.1:5000/consultar_pontos?cpf=${cpf}`);
            const resultado = await response.json();
            if (response.ok) {
                saldoAtual = resultado.pontos;
                document.getElementById('saldo-anterior').innerText = saldoAtual;
                calcularPontosGanhos();
            }
        } catch (e) { console.log("Aguardando servidor..."); }
    }
});
