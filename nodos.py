# nodos.py
contador_etiquetas = 0

def nueva_etiqueta():
    global contador_etiquetas
    contador_etiquetas += 1
    return f"L{contador_etiquetas}"

class NodoAST:
    def traducirAsm(self, tabla):
        raise NotImplementedError()

class NodoPrograma(NodoAST):
    def __init__(self, cuerpo):
        self.cuerpo = cuerpo

    def traducirAsm(self, tabla):
        asm = "SECTION .bss\n"
        for var in tabla.variables:
            asm += f"    var_{var} resd 1\n"
            

        asm += "\nSECTION .data\n"
        asm += "    fmt db '%d', 10, 0\n" 
        
        asm += "\nSECTION .text\n"
        asm += "    extern printf\n"
        asm += "    global _start\n\n"
        asm += "_start:\n"
        
        
        for instruccion in self.cuerpo:
            asm += instruccion.traducirAsm(tabla)
            
        
        asm += "\n    ; Terminar programa\n"
        asm += "    mov eax, 1\n"
        asm += "    mov ebx, 0\n"
        asm += "    int 0x80\n"
        return asm

class NodoAsignacion(NodoAST):
    def __init__(self, nombre, expresion):
        self.nombre = nombre
        self.expresion = expresion

    def traducirAsm(self, tabla):
        tabla.registrar_variable(self.nombre)
        asm = self.expresion.traducirAsm(tabla)
        asm += f"    pop eax\n"
        asm += f"    mov [var_{self.nombre}], eax\n\n"
        return asm

class NodoOperacion(NodoAST):
    def __init__(self, izquierda, operador, derecha):
        self.izquierda = izquierda
        self.operador = operador
        self.derecha = derecha

    def traducirAsm(self, tabla):
        asm = self.izquierda.traducirAsm(tabla)
        asm += self.derecha.traducirAsm(tabla)
        asm += "    pop ebx\n"
        asm += "    pop eax\n"
        
        if self.operador == '+': asm += "    add eax, ebx\n"
        elif self.operador == '-': asm += "    sub eax, ebx\n"
        elif self.operador == '*': asm += "    imul eax, ebx\n"
        elif self.operador == '>':
            etiq_true = nueva_etiqueta()
            etiq_fin = nueva_etiqueta()
            asm += "    cmp eax, ebx\n"
            asm += f"    jg {etiq_true}\n"
            asm += "    mov eax, 0\n"
            asm += f"    jmp {etiq_fin}\n"
            asm += f"{etiq_true}:\n"
            asm += "    mov eax, 1\n" 
            asm += f"{etiq_fin}:\n"
            
        asm += "    push eax\n"
        return asm

class NodoEscribir(NodoAST):
    def __init__(self, expresion):
        self.expresion = expresion

    def traducirAsm(self, tabla):
        asm = "; -- Imprimir --\n"
        asm += self.expresion.traducirAsm(tabla)
        asm += "    pop eax\n"
        asm += "    push eax\n"     
        asm += "    push fmt\n"      
        asm += "    call printf\n"    
        asm += "    add esp, 8\n\n"  
        return asm

class NodoSi(NodoAST):
    def __init__(self, condicion, cuerpo):
        self.condicion = condicion
        self.cuerpo = cuerpo

    def traducirAsm(self, tabla):
        etiqueta_fin = nueva_etiqueta()
        asm = "; -- Bloque SI --\n"
        asm += self.condicion.traducirAsm(tabla)
        asm += "    pop eax\n"
        asm += "    cmp eax, 0\n"
        asm += f"    je {etiqueta_fin}\n" 
        
        
        for inst in self.cuerpo:
            asm += inst.traducirAsm(tabla)
            
        asm += f"{etiqueta_fin}:\n\n"
        return asm

class NodoNumero(NodoAST):
    def __init__(self, valor):
        self.valor = valor
    def traducirAsm(self, tabla):
        return f"    push {self.valor}\n"

class NodoIdentificador(NodoAST):
    def __init__(self, nombre):
        self.nombre = nombre
    def traducirAsm(self, tabla):
        tabla.verificar_variable(self.nombre)
        return f"    mov eax, [var_{self.nombre}]\n    push eax\n"