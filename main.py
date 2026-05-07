from lexico import identificar_tokens
from tabla_simbolos import TablaSimbolos

def simular_ejercicio():
    ts = TablaSimbolos()
    
    print("Simulando Momento A...")
    ts.registrar_variable("x", "int")
    ts.entrar_ambito()
    ts.registrar_variable("a", "int")
    ts.registrar_variable("y", "int")
    print(f"Pila de Ámbitos: {ts.ambitos}")

    print("\nSimulando Momento B (Bloque interno)...")
    ts.entrar_ambito()
    ts.registrar_variable("x", "float")
    print(f"Pila de Ámbitos: {ts.ambitos}")
    print(f"Tipo de 'x' detectado: {ts.obtener_tipo_variable('x')}")

    print("\nSimulando Momento C...")
    ts.salir_ambito() 
    print(f"Pila de Ámbitos tras salir del bloque: {ts.ambitos}")
    
    try:
        ts.obtener_tipo_variable("z")
    except Exception as e:
        print(f"Error detectado: {e}")

    ts.imprimir_resumen_final()

if __name__ == "__main__":
    simular_ejercicio()