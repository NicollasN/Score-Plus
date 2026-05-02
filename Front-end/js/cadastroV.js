async function cadastrar() {
    // Pegando os valores dos campos de entrada
    const nomeInput = document.getElementById('nome');
    const matriculaInput = document.getElementById('matricula');
    
    // Verificando se os campos existem na tela
    if (!nomeInput || !matriculaInput) {
        console.error("Erro: Campos 'nome' ou 'matricula' não encontrados no HTML.");
        alert("Erro interno: Campos de entrada não encontrados.");
        return;
    }

    const nome = nomeInput.value.trim();
    const matricula = matriculaInput.value.trim();
    
    // Validação básica no front-end
    if (!nome || !matricula) {
        alert("Por favor, preencha todos os campos.");
        return;
    }

    // Dados que serão enviados para o Python
    const dados = {
        nome: nome,
        matricula: parseInt(matricula) // Garante que a matrícula seja enviada como número
    };

    console.log("Enviando dados para o servidor:", dados);

    try {
        // O fetch envia os dados para a rota do back-end Python (Flask)
        const response = await fetch('http://127.0.0.1:5000/cadastrar_vendedor', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(dados)
        });

        const resultado = await response.json();

        if (response.ok) {
            alert(`Sucesso: ${resultado.mensagem}`);
            // Redireciona para a tela de login após o sucesso
            window.location.href = 'loginV.html'; 
        } else {
            alert(`Erro: ${resultado.erro}`);
        }
    } catch (error) {
        console.error('Erro na requisição:', error);
        alert("Erro ao conectar com o servidor. Certifique-se de que o app.py está rodando.");
    }
}
