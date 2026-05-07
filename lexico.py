import re

class CompilerError(Exception): 
    """Clase base para errores del compilador"""
    pass

class LexicalError(CompilerError): 
    """Error específico del análisis léxico"""
    pass

# Patrones de tokens actualizados para "El Laberinto de los Ámbitos"
token_patron = {
    # Agregados tipos: int, float, void
    "KEYWORD": r'\b(inicio|fin|si|entonces|finsi|escribir|int|float|void)\b',
    "IDENTIFIER": r'\b[a-zA-Z_][a-zA-Z0-9_]*\b',
    # Actualizado para reconocer decimales (ej: 5.5)
    "NUMBER": r'\b\d+(\.\d+)?\b',
    "OPERATOR": r'(==|!=|<=|>=|>|<|[+\-*/=])',
    # Agregadas llaves { } para bloques anidados
    "DELIMITER": r'[(){}]',
    "WHITESPACE": r'\s+',
}

def identificar_tokens(texto):
    """
    Escanea el texto de entrada y devuelve una lista de tuplas (TIPO, VALOR).
    Lanza LexicalError si encuentra un carácter no reconocido.
    """

    patron_general = "|".join(f"(?P<{token}>{patron})" for token, patron in token_patron.items())
    patron_regex = re.compile(patron_general)
    
    tokens_encontrados = []
    ultimo_indice = 0
    
    for match in patron_regex.finditer(texto):

        inicio = match.start()
        if inicio > ultimo_indice:
            segmento_invalido = texto[ultimo_indice:inicio].strip()
            if segmento_invalido:
                raise LexicalError(f"Error Léxico: Carácter o símbolo no reconocido '{segmento_invalido}'")
        
        for tipo, valor in match.groupdict().items():
            if valor is not None:
                if tipo != "WHITESPACE":
                    tokens_encontrados.append((tipo, valor))
                break
        
        ultimo_indice = match.end()
    
    if ultimo_indice < len(texto):
        resto = texto[ultimo_indice:].strip()
        if resto:
            raise LexicalError(f"Error Léxico: Carácter no reconocido al final: '{resto}'")
                
    return tokens_encontrados

if __name__ == "__main__":
    prueba = "int x = 10; { float y = 5.5; }"
    try:
        resultado = identificar_tokens(prueba)
        for t in resultado:
            print(f"Token: {t[0]:12} | Valor: {t[1]}")
    except LexicalError as e:
        print(e)