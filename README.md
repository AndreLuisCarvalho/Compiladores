# 💻 Compilador Simples de Expressões (Python & Web)

Este é um projeto fundamental que demonstra as etapas de Análise Léxica e Sintática, interpretando expressões matemáticas com **Soma (`+`)** e **Multiplicação (`*`)** e exibindo o resultado em **Decimal** e **Hexadecimal**.

O código foi feito em Python e possui uma interface Web simples para visualização.

---

## 🚀 Como Usar o Compilador

### 1. Pré-requisitos

Para rodar o código, você só precisa ter o **Python 3** instalado no seu sistema.

### 2. Baixar o Projeto (Via Git)

1.  **Clone o Repositório:**
    ```bash
    git clone [SEU_LINK_DO_REPOSITORIO]
    ```
2.  **Entre na Pasta:**
    ```bash
    cd nome-da-pasta-do-projeto
    ```

### 3. Execução (Modo Terminal)

Este modo usa o `main.py` diretamente para uma experiência de linha de comando.

1.  **Abra o Terminal** no VS Code (`Ctrl+'` ou `Terminal > New Terminal`).
2.  **Execute o Arquivo:**
    ```bash
    py main.py
    ```
3.  **Interaja:** Digite sua expressão no prompt `>>>` (Ex: `5 + 10 * 2`) e pressione **Enter**. Digite `sair` para fechar o programa.

### 4. Execução (Modo Web/Visual)

Este modo usa o `index.html` para simular o processo de compilação em uma interface gráfica.

1.  Localize o arquivo **`index.html`** na pasta do projeto.
2.  **Dê um duplo clique** nele para abri-lo em qualquer navegador (Chrome, Edge, Firefox, etc.).
3.  Digite a expressão na caixa de texto e pressione **Enter** para ver o resultado formatado.
    *(Atenção: A interface web usa JavaScript para SIMULAR o cálculo, mas o motor principal do compilador está no `main.py`)*

---

## 🧠 Como o Compilador Funciona

O projeto `main.py` é um **Interpretador simples** que processa as expressões em três etapas essenciais, implementadas manualmente (sem o uso de bibliotecas externas como PLY):

### 1. Análise Léxica (`lexer()`)

* **Função:** Transforma a expressão digitada (string) em uma lista de **Tokens** (unidades atômicas).
* **Exemplo:** `"5 + 10 * 2"` se torna Tokens como `NUMBER(5)`, `PLUS`, `NUMBER(10)`, etc.
* **Importância:** É a primeira camada de validação. Se um caractere ilegal for encontrado, ele sinaliza um **Erro Léxico**.

### 2. Análise Sintática e Semântica (`Parser`)

* **Função:**
    * **Verificação Sintática:** Garante que a sequência de Tokens seja gramaticalmente correta (Ex: não aceita `* + 5`).
    * **Precedência:** Utiliza regras de análise (Descida Recursiva) para garantir que a **Multiplicação (`*`)** seja calculada **antes** da **Soma (`+`)**, seguindo a ordem matemática padrão.
* **Interpretação:** Enquanto verifica a sintaxe, o Parser executa o cálculo, gerando o resultado numérico final.

### 3. Geração de Saída

* **Função:** Apresentar o resultado final do Parser ao usuário em formatos comuns de programação:
    * **Resultado Decimal:** O valor final do cálculo (Base 10).
    * **Resultado Hexadecimal:** A representação do valor em Base 16 (`0x...`).