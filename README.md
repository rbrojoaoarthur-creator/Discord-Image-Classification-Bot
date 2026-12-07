markdown
# 🤖 Discord AI Image Classifier

> Um bot para Discord em Python que analisa e identifica imagens enviadas no chat usando Inteligência Artificial! 🧠✨

---

## 🚀 O que ele faz?

Você manda uma foto no Discord com o comando `$check` e o bot usa um modelo de Machine Learning (Keras/TensorFlow) para descobrir o que está na imagem — dizendo exatamente o que é e o nível de certeza da IA. 🎯

### 🛠️ Tecnologias
* 🐍 **Python 3**
* 💬 **discord.py** (Integração com o Discord)
* 🧠 **TensorFlow / tf-keras** (Inteligência Artificial)
* 🖼️ **Pillow & NumPy** (Processamento de imagens)

---

## 📁 Estrutura de Arquivos

Coloque os arquivos do seu modelo na mesma pasta do código:

```text
📦 seu-bot
 ┣ 📜 bot.py           # Comandos e eventos do Discord
 ┣ 📜 model.py         # Cérebro da IA (processamento e previsão)
 ┣ 🧠 keras_model.h5   # Seu modelo treinado
 ┗ 📄 labels.txt       # Nomes das classes do modelo
```

---

## ⚡ Como Rodar em 3 Passos

1. **Instale as dependências:**
   ```bash
   pip install discord.py tensorflow tf-keras pillow numpy
   ```

2. **Adicione o Token do seu Bot:**
   No arquivo `bot.py`, coloque o token gerado no [Discord Developer Portal](https://discord.com) *(lembre-se de ativar a opção **Message Content Intent**)*:
   ```python
   bot.run("SEU_TOKEN_AQUI")
   ```

3. **Inicie o bot:**
   ```bash
   python bot.py
   ```
   Se aparecer `Nós estamos logados como...` no terminal, já está funcionando! 🎉

---

## 🎮 Comandos

| Comando | Como usar | O que faz |
| :--- | :--- | :--- |
| `$hello` | `$hello` | 👋 Dá um oi e testa se o bot está online. |
| `$heh` | `$heh 5` | 😂 Repete "he" quantas vezes você pedir. |
| `$check` | `$check` + 📎 *anexo* | 🔍 Analisa a imagem anexada e revela o resultado! |

### 💡 Exemplo prático:
> **Você:** *(envia uma foto)* `$check`  
> **Bot:** `Cachorro com (97% de certeza)` 🐶

---

## 📝 Licença

Livre para usar, estudar e modificar! 🚀
