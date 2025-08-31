# --- 1. Modelo de Memoria y Carga de Datos ---
# Se utiliza el modelo solicitado: una lista de diccionarios.
memoria = []

# Datos para los vectores
vector_a = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
vector_b = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]

# Cargamos los vectores en la memoria.
# Vector A en direcciones 0-9, Vector B en 10-19, Resultado en 20-29.
for i in range(10):
    memoria.append({i: vector_a[i]})
    memoria.append({10 + i: vector_b[i]})
# Inicializamos el espacio para el resultado
for i in range(10):
    memoria.append({20 + i: 0})

# Función auxiliar para leer y escribir en el nuevo modelo de memoria
def acceder_memoria(direccion, valor=None):
    """
    Lee o escribe en la memoria.
    Si 'valor' es None, lee el dato.
    Si 'valor' tiene un dato, lo escribe.
    """
    for celda in memoria:
        if direccion in celda:
            if valor is None:
                return celda[direccion] # Modo lectura
            else:
                celda[direccion] = valor # Modo escritura
                return
    # Si la dirección no existe, la crea (para la escritura inicial)
    if valor is not None:
        memoria.append({direccion: valor})

# --- 2. Arquitectura CISC ---
def instruccion_summem_cisc(dir_op1, dir_op2, dir_destino):
    """Simula la instrucción compleja SUMMEM."""
    operando1 = acceder_memoria(dir_op1)
    operando2 = acceder_memoria(dir_op2)
    resultado = operando1 + operando2
    acceder_memoria(dir_destino, resultado)
    return resultado

# --- 3. Arquitectura RISC ---
registros = {'R1': 0, 'R2': 0, 'R3': 0}

def instruccion_load(registro, direccion):
    """Carga un valor de memoria a un registro."""
    registros[registro] = acceder_memoria(direccion)

def instruccion_add(reg_dest, reg_op1, reg_op2):
    """Suma valores de dos registros."""
    registros[reg_dest] = registros[reg_op1] + registros[reg_op2]

def instruccion_store(registro, direccion):
    """Guarda un valor de un registro en memoria."""
    acceder_memoria(direccion, registros[registro])


# --- 4. Ejecución y Análisis ---

# a) Modelado funcional y ejecución
print("--- Ejecución del Programa en CISC ---")
for i in range(10):
    res = instruccion_summem_cisc(i, 10 + i, 20 + i)
    print(f"CISC | SUMMEM M[{i}], M[{10+i}] -> M[{20+i}] | Resultado: {res}")

# Guardamos el resultado de CISC para la comparación final
resultado_cisc = [acceder_memoria(20 + i) for i in range(10)]

# Reiniciamos el área de resultado para la simulación RISC
for i in range(10):
    acceder_memoria(20 + i, 0)

print("\n--- Ejecución del Programa en RISC ---")
for i in range(10):
    print(f"\nProcesando elemento {i}:")
    instruccion_load('R1', i)
    print(f"RISC | LOAD  R1, M[{i}]")
    instruccion_load('R2', 10 + i)
    print(f"RISC | LOAD  R2, M[{10+i}]")
    instruccion_add('R3', 'R1', 'R2')
    print(f"RISC | ADD   R3, R1, R2")
    instruccion_store('R3', 20 + i)
    print(f"RISC | STORE M[{20+i}], R3")

# Guardamos el resultado de RISC
resultado_risc = [acceder_memoria(20 + i) for i in range(10)]

# b) Determinación de instrucciones y ciclos
# CISC
instrucciones_cisc = 10
ciclos_cisc = instrucciones_cisc * 3

# RISC
instrucciones_risc = 10 * 4
ciclos_risc = instrucciones_risc * 1

# --- 5. Resultados del Análisis ---
print("\n" + "="*40)
print("      ANÁLISIS DE RENDIMIENTO")
print("="*40)
print("\n## Arquitectura CISC")
print(f"• **Cantidad total de instrucciones ejecutadas:** {instrucciones_cisc}")
print(f"• **Cantidad de ciclos necesarios:** {instrucciones_cisc} instrucciones * 3 ciclos/inst. = **{ciclos_cisc} ciclos**")


print("\n## Arquitectura RISC")
print(f"• **Cantidad total de instrucciones ejecutadas:** {instrucciones_risc}")
print(f"• **Cantidad de ciclos necesarios:** {instrucciones_risc} instrucciones * 1 ciclo/inst. = **{ciclos_risc} ciclos**")

if ciclos_cisc < ciclos_risc:
    print(f"✅ Para esta tarea, la arquitectura CISC es más eficiente, completando el trabajo en {ciclos_cisc} ciclos.")
else:
    print(f"✅ Para esta tarea, la arquitectura RISC es más eficiente, completando el trabajo en {ciclos_risc} ciclos.")

print("\n" + "="*40)
print("      VERIFICACIÓN DE RESULTADOS")
print("="*40)
print(f"\n• Resultado final CISC: {resultado_cisc}")
print(f"• Resultado final RISC: {resultado_risc}")

if resultado_cisc == resultado_risc:
    print("\n**✅ ¡Correcto!** Ambas arquitecturas produjeron exactamente el mismo resultado.")
else:
    print("\n**❌ ¡Error!** Las arquitecturas produjeron resultados diferentes.")