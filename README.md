# 🤖 Bot Classificador de Imagens no Discord

> Um bot open-source para Discord construído em Python que utiliza Inteligência Artificial para analisar e identificar imagens enviadas pelos usuários diretamente no chat! 🚀🧠

🔗 **[Adicione o Bot ao seu Servidor Discord](https://discord.com)** *(substitua pelo link de convite do seu bot, se estiver online)*

---

## 📖 Sobre o Projeto

Este bot conecta um servidor do **Discord** a um modelo de **Machine Learning** treinado (compatível com modelos do *Google Teachable Machine* / Keras). 

### ⚙️ Como a Inteligência Artificial funciona por baixo dos panos?
Quando um usuário envia uma imagem usando o comando `$check`, o bot executa o seguinte fluxo automático:
1. 📥 **Captura:** Baixa o anexo enviado na mensagem do Discord.
2. 🖼️ **Pré-processamento (`model.py`):** Converte a imagem para o padrão RGB, redimensiona para `224x224` pixels (mantendo a proporção com `ImageOps.fit`) e normaliza os valores dos pixels entre `-1` e `1`.
3. 🧠 **Classificação:** Envia a matriz da imagem para a rede neural (`keras_model.h5`), que calcula as probabilidades para cada categoria listada no arquivo `labels.txt`.
4. 💬 **Resposta:** Retorna no chat a classe com maior pontuação e a porcentagem de certeza da IA!

---

## 📸 Demonstração

Veja o bot em ação classificando imagens no Discord:

![Demonstração do Bot Classificador](./assets/exemplo-bot.png)
*(💡 Dica: Tire um print ou grave um GIF do bot respondendo no seu Discord, salve na pasta do projeto e substitua o caminho acima!)*

---

## 🎮 Comandos Disponíveis

O prefixo utilizado pelo bot é **`$`**:

* 👋 **`$hello`** — Verifica se o bot está online e responde com uma saudação.
* 😂 **`$heh [número]`** — Repete a sílaba `"he"` a quantidade de vezes escolhida (padrão: `5`).
* 🔍 **`$check` + 📎 *[Imagem Anexada]*** — Analisa a imagem enviada e responde o que ela é junto com o nível de confiança da IA.

---

## 🚀 Como Rodar o Projeto Localmente

### 📦 Pré-requisitos
* **Python 3.8+** instalado
* Arquivos do modelo treinado (`keras_model.h5` e `labels.txt`) na pasta raiz do projeto
* Um Token de Bot criado no [Discord Developer Portal](https://discord.com) com a permissão **Message Content Intent** ativada

### 🛠️ Instalação e Execução

1. **Clone este repositório:**
   ```bash
   git clone https://github.com
   cd seu-repositorio
   ```

2. **Instale as bibliotecas necessárias:**
   ```bash
   pip install discord.py tensorflow tf-keras pillow numpy
   ```

3. **Configure o Token:**
   Abra o arquivo principal (`bot.py`) e insira o token do seu bot na última linha:
   ```python
   bot.run("SEU_TOKEN_AQUI")
   ```

4. **Execute o bot:**
   ```bash
   python bot.py
   ```
   Pronto! Assim que aparecer `Nós estamos logados como...` no terminal, ele já estará ativo no Discord. ✨

---

## 📂 Estrutura de Arquivos

```text
📦 seu-repositorio
 ┣ 📜 bot.py           # Gerencia os comandos e eventos do Discord
 ┣ 📜 model.py         # Contém a função get_class() que processa a imagem e roda a IA
 ┣ 🧠 keras_model.h5   # Modelo de IA treinado
 ┣ 📄 labels.txt       # Lista de classes que o modelo reconhece
 ┣ 📜 LICENSE          # Termos da licença open-source
 ┗ 📘 README.md        # Documentação do projeto
```

---

## 📄 Licença

Este projeto é **Open-Source** e está licenciado sob a **Licença MIT** — veja o arquivo [LICENSE](LICENSE) para mais detalhes. Sinta-se à vontade para usar, estudar e contribuir! 🌟

