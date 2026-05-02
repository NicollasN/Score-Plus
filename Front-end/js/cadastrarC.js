async function cadastrarC () {
    const nome = document.getElementById('nome-cliente').value.trim();
    const cpf = document.getElementById('cpf-cliente').value.trim();
    
    if (!nome || !cpf) {
        alert("Por favor, preencha todos os campos.");
        return;
    }

    const dados = {
        nome: nome,
        cpf: cpf
    };

    try {
        const response = await fetch('http://127.0.0.1:5000/cadastrar_cliente_automatico', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(dados)
        });

        const resultado = await response.json();

        if (response.ok) {
            alert(`Sucesso: ${resultado.mensagem}`);
            window.location.href = 'entrarPontosC.html';
        } else {
            alert(`Erro: ${resultado.erro}`);
        }
    } catch (error) {
        console.error('Erro na requisição:', error);
        alert("Erro ao conectar com o servidor Python.");
    }
}