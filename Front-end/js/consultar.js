async function consultar() {
    const cpf = document.getElementById('cpf').value;
    
    if (!cpf) {
        alert("Por favor, insira o CPF do cliente.");
        return;
    }

    try {
        const response = await fetch(`http://127.0.0.1:5000/consultar_pontos?cpf=${cpf}`);
        const resultado = await response.json();

        if (response.ok) {
            document.getElementById('resultado-consulta').style.display = 'block';
            document.getElementById('nome-cliente').innerText = resultado.nome;
            document.getElementById('saldo-cliente').innerText = resultado.pontos;
        } else {
            alert(`Erro: ${resultado.erro}`);
            document.getElementById('resultado-consulta').style.display = 'none';
        }
    } catch (error) {
        console.error('Erro na requisição:', error);
        alert("Erro ao conectar com o servidor Python.");
    }
}
