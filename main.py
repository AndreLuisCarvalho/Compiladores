# main.py - Compilador/Interpretador Simples em um Único Arquivo
# Linguagem: Expressões de soma e multiplicação de números inteiros (Ex: 5 + 10 * 2)

import sys

# --- 1. ANALISADOR LÉXICO (LEXER) ---
# O Lexer transforma a string de entrada em Tokens.

class Token:
    def __init__(self, tipo, valor=None):
        self.tipo = tipo
        self.valor = valor

    def __repr__(self):
        return f"Token({self.tipo}, {self.valor})"

def lexer(texto):
    tokens = []
    i = 0
    while i < len(texto):
        char = texto[i]

        # Ignorar espaços
        if char.isspace():
            i += 1
            continue

        # Números
        if char.isdigit():
            num_str = ''
            while i < len(texto) and texto[i].isdigit():
                num_str += texto[i]
                i += 1
            tokens.append(Token('NUMBER', int(num_str)))
            continue

        # Operadores
        if char == '+':
            tokens.append(Token('PLUS'))
        elif char == '*':
            tokens.append(Token('TIMES'))
        else:
            # Caractere Ilegal
            raise ValueError(f"Erro Léxico: Caractere ilegal encontrado: '{char}' na posição {i}")
        
        i += 1
        
    return tokens

# --- 2. ANALISADOR SINTÁTICO/INTERPRETADOR (PARSER) ---
# O Parser agora implementa a Precedência: Multiplicação antes da Soma.

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self.token_atual = self.tokens[0] if self.tokens else None

    def avancar(self):
        """Move para o próximo token"""
        self.pos += 1
        self.token_atual = self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def erro_sintatico(self, esperado):
        raise SyntaxError(
            f"Erro Sintático: Esperado '{esperado}', mas encontrado '{self.token_atual.tipo}' em: {self.tokens}"
        )

    # Nível 1: Soma/Subtração (Mais baixa precedência)
    def parse_expression(self):
        """expressao -> termo (PLUS termo)*"""
        resultado = self.parse_term()

        while self.token_atual and self.token_atual.tipo == 'PLUS':
            op_tipo = self.token_atual.tipo
            self.avancar() # Consome PLUS
            termo_direito = self.parse_term()

            # Realiza a Soma
            if op_tipo == 'PLUS':
                resultado += termo_direito
            # (Adicionar MINUS aqui se necessário)

        return resultado

    # Nível 2: Multiplicação/Divisão (Média precedência)
    def parse_term(self):
        """termo -> fator (TIMES fator)*"""
        resultado = self.parse_factor()

        while self.token_atual and self.token_atual.tipo == 'TIMES':
            op_tipo = self.token_atual.tipo
            self.avancar() # Consome TIMES
            fator_direito = self.parse_factor()

            # Realiza a Multiplicação
            if op_tipo == 'TIMES':
                resultado *= fator_direito
            # (Adicionar DIVISAO aqui se necessário)

        return resultado

    # Nível 3: Números (Mais alta precedência / Valores literais)
    def parse_factor(self):
        """fator -> NUMBER"""
        token = self.token_atual

        if token and token.tipo == 'NUMBER':
            self.avancar() # Consome o token NUMBER
            return token.valor
        else:
            self.erro_sintatico('NUMBER')

# --- 3. FUNÇÃO PRINCIPAL ---

def compilar_e_executar(texto_entrada):
    """Orquestra o processo de Lexer e Parser/Interpretação."""
    try:
        # 1. Lexer (Análise Léxica)
        tokens = lexer(texto_entrada)
        if not tokens:
            return None

        # 2. Parser (Análise Sintática e Interpretação)
        parser_obj = Parser(tokens)
        resultado_decimal = parser_obj.parse_expression()

        if parser_obj.token_atual is not None:
             raise SyntaxError(f"Erro Sintático: Entrada não consumida após o cálculo. Token restante: {parser_obj.token_atual}")

        # 3. Saída (Geração de Código/Resultado)
        resultado_hex = hex(resultado_decimal)
        
        print("\n--- Resultado da Compilação ---")
        print(f"Expressão Processada: {texto_entrada.strip()}")
        print(f"Tokens Gerados: {tokens}")
        print("-" * 33)
        print(f"Resultado Decimal: {resultado_decimal}")
        print(f"Resultado Hexadecimal: {resultado_hex}")
        print("-------------------------------")
        
    except (ValueError, SyntaxError) as e:
        print(f"\n--- ERRO NA EXPRESSÃO ---")
        print(e)
        print("-------------------------")
    except Exception as e:
        print(f"\n--- ERRO INESPERADO ---")
        print(f"Um erro grave ocorreu: {e}")
        print("-----------------------")


# --- 4. LOOP INTERATIVO ---

def iniciar_compilador():
    print("======================================================")
    print("COMPILADOR SIMPLES (Soma e Multiplicação de Inteiros)")
    print("======================================================")
    print("Instruções: Digite expressões (Ex: 5 + 10 * 2).")
    print("Digite 'sair' para encerrar.")
    
    while True:
        # Pede a entrada ao usuário
        entrada = input("\n>>> ")
        
        if entrada.lower().strip() == 'sair':
            print("Compilador encerrado. Até logo!")
            break
        
        if entrada.strip():
            compilar_e_executar(entrada)

# Inicia o compilador
if __name__ == '__main__':
    iniciar_compilador()