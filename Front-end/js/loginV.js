async function entrar() {
    const matricula = document.getElementById('matricula').value;
    
    if (!matricula) {
        alert("Por favor, insira sua matrícula.");
        return;
    }

    try {
        const response = await fetch('http://127.0.0.1:5000/login', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ matricula: matricula })
        });

        const resultado = await response.json();

        if (response.ok) {
            // Salva a matrícula na sessão do navegador para usar depois
            localStorage.setItem('vendedor_matricula', matricula);
            window.location.href = 'entrarPontosC.html';
        } else {
            alert(`Erro: ${resultado.erro}`);
        }
    } catch (error) {
        console.error('Erro na requisição:', error);
        alert("Erro ao conectar com o servidor Python.");
    }
}
