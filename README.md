# Automação de Envio de Mensagens no WhatsApp Web

Este projeto automatiza o envio de mensagens no **WhatsApp Web** utilizando **Python** e **Selenium**.  
A aplicação lê uma lista de contatos de um arquivo Excel, envia a mensagem personalizada para cada número e lida com exceções, como números inválidos, sem interromper o processo.

## Funcionalidades
- Envio automático de mensagens para uma lista de contatos.
- Detecção de números inválidos e continuação do processo.
- Intervalos aleatórios entre envios para simular comportamento humano.
- Tratamento de erros e exibição de logs no console.

## Tecnologias Utilizadas
- [Python 3](https://www.python.org/)
- [Selenium](https://www.selenium.dev/)
- [Pandas](https://pandas.pydata.org/)
- [ChromeDriver](https://chromedriver.chromium.org/)

## Estrutura do Projeto
```
whatsapp-automacao/
│
├── enviar_mensagens.py  # Script principal
├── teste.xlsx           # Planilha de contatos (Nome, Número, Mensagem)
└── requisitos.txt       # Dependências do projeto
```

## Como Usar

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/SEU-USUARIO/whatsapp-automacao.git
   cd whatsapp-automacao
   ```

2. **Instale as dependências:**
   ```bash
   pip install -r requisitos.txt
   ```

3. **Configure a planilha `teste.xlsx`:**
   - Deve conter as colunas: `Nome`, `Número` (com DDI e DDD) e `Mensagem`.
   Ex: 5573995486518

4. **Execute o script:**
   ```
   python main.py
   ```
   - O WhatsApp Web será aberto e você deverá escanear o QR Code.
   - O envio começará automaticamente após a autenticação.

## Observações Importantes
- Utilize apenas números válidos e respeite as diretrizes de uso do WhatsApp.
- Automação em excesso pode levar a bloqueios temporários, utilize de forma consciente.
- Certifique-se de que o [ChromeDriver](https://chromedriver.chromium.org/) esteja instalado e compatível com a versão do seu navegador.

## Exemplo de Execução
Trecho do código responsável por pular números inválidos:
```python
if numero_invalido(navegador):
    print(f"Número inválido: {numero}. Pulando para o próximo.")
    continue
```

## Licença
Este projeto é de uso educacional e não tem vínculo com o WhatsApp Inc.
