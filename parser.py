from lexico import CompilerError
from nodos import *

class SyntaxError(CompilerError): pass

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
    
    
    def actual(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None
    
    def coincidir(self, tipo_esperado, valor_esperado=None):
        tok = self.actual()
        if tok and tok[0] == tipo_esperado and (valor_esperado is None or tok[1] == valor_esperado):
            self.pos += 1
            return tok[1]
        raise SyntaxError(f"Error de sintaxis: se esperaba {tipo_esperado} '{valor_esperado or ''}', pero se encontró {tok}")

    def parsear(self):
        self.coincidir('KEYWORD', 'inicio')
        cuerpo = []
        while self.actual() and self.actual()[1] != 'fin':
            cuerpo.append(self.sentencia())
        self.coincidir('KEYWORD', 'fin')
        return NodoPrograma(cuerpo)
        
    def sentencia(self):
        tok = self.actual()
        if tok[0] == 'IDENTIFIER':
            nombre = self.coincidir('IDENTIFIER')
            self.coincidir('OPERATOR', '=')
            expr = self.expresion()
            return NodoAsignacion(nombre, expr)
            
        elif tok[1] == 'escribir':
            self.coincidir('KEYWORD', 'escribir')
            self.coincidir('DELIMITER', '(')
            expr = self.expresion()
            self.coincidir('DELIMITER', ')')
            return NodoEscribir(expr)
            
        elif tok[1] == 'si':
            self.coincidir('KEYWORD', 'si')
            self.coincidir('DELIMITER', '(')
            condicion = self.expresion()
            self.coincidir('DELIMITER', ')')
            self.coincidir('KEYWORD', 'entonces')
            cuerpo_si = []
            while self.actual() and self.actual()[1] != 'finsi':
                cuerpo_si.append(self.sentencia())
            self.coincidir('KEYWORD', 'finsi')
            return NodoSi(condicion, cuerpo_si)
            
        else:
            raise SyntaxError(f"Instrucción no reconocida: {tok}")

    def expresion(self):
        izq = self.termino()
        while self.actual() and self.actual()[0] == 'OPERATOR' and self.actual()[1] in ['+', '-', '>']:
            op = self.coincidir('OPERATOR')
            der = self.termino()
            izq = NodoOperacion(izq, op, der)
        return izq

    def termino(self):
        izq = self.factor()
        while self.actual() and self.actual()[0] == 'OPERATOR' and self.actual()[1] in ['*', '/']:
            op = self.coincidir('OPERATOR')
            der = self.factor()
            izq = NodoOperacion(izq, op, der)
        return izq

    def factor(self):
        tok = self.actual()
        if tok[0] == 'NUMBER':
            return NodoNumero(self.coincidir('NUMBER'))
        elif tok[0] == 'IDENTIFIER':
            return NodoIdentificador(self.coincidir('IDENTIFIER'))
        elif tok[1] == '(':
            self.coincidir('DELIMITER', '(')
            expr = self.expresion()
            self.coincidir('DELIMITER', ')')
            return expr
        raise SyntaxError(f"Factor no válido: {tok}")