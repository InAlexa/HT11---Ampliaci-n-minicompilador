from lexico import CompilerError

class SemanticError(CompilerError): pass

class TablaSimbolos:
    def __init__(self):
        self.ambitos = [{}] 
        self.historial_ambitos = []

    def entrar_ambito(self):
        self.ambitos.append({})

    def salir_ambito(self):
        if len(self.ambitos) > 1:
            self.historial_ambitos.append(self.ambitos.pop())

    def registrar_variable(self, nombre, tipo="int"):
        self.ambitos[-1][nombre] = tipo

    def obtener_tipo_variable(self, nombre):
        for ambito in reversed(self.ambitos):
            if nombre in ambito:
                return ambito[nombre]
        raise SemanticError(f"Error Semántico: La variable '{nombre}' no está declarada.")

    def imprimir_resumen_final(self):
        print("\nRESUMEN FINAL DE LA TABLA DE SÍMBOLOS")
        print(f"Ámbitos cerrados procesados: {len(self.historial_ambitos)}")
        print(f"Variables en ámbito global: {list(self.ambitos[0].keys())}")