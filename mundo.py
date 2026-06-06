# Código base inicial (No modificar)
carreras: tuple[str, ...] = ("Ingeniería de Software", "Contabilidad", "Derecho")

personas: list[tuple[str, str, int, int]] = [
    # nombre, apellido, edad, carrera
]
 
estudiantes: list[dict[str, str | int]] = [
    # Lista de diccionario con nombre, apellido, edad, carrera
]

# 1. Ciclo para solicitar los datos de 5 usuarios
for _ in range(5):
    print(f"--- Registro de Estudiante {_ + 1} ---")
    nombre = input("Ingrese el nombre: ")
    apellido = input("Ingrese el apellido: ")
    edad = int(input("Ingrese la edad (número entero): "))
    carrera_indice = int(input("Ingrese el número de carrera (0: Software, 1: Contabilidad, 2: Derecho): "))
    
    # Crear la tupla y agregarla a la lista personas
    persona_tupla = (nombre, apellido, edad, carrera_indice)
    personas.append(persona_tupla)
    print("")

# 2. Recorrer la lista personas para construir los diccionarios
for persona in personas:
    nom = persona[0]
    ape = persona[1]
    ed = persona[2]
    idx_carrera = persona[3]
    
    # Obtener el nombre de la carrera usando el índice
    nombre_carrera = carreras[idx_carrera]
    
    # Crear el diccionario con las claves solicitadas
    estudiante_dict = {
        "nombre": nom,
        "apellido": ape,
        "edad": ed,
        "carrera": nombre_carrera
    }
    
    # Agregar el diccionario a la lista estudiantes
    estudiantes.append(estudiante_dict)

# 3. Recorrer la lista estudiantes y mostrar la información formateada
for estudiante in estudiantes:
    # Se extrae solo el primer nombre de la carrera (ej. "Ingeniería") si se desea exacto al formato del enunciado,
    # o la carrera completa. Aquí usamos split() para mostrar "Ingeniería" si es "Ingeniería de Software".
    nombre_corto_carrera = estudiante['carrera'].split()[0]
    
    print(f"{estudiante['nombre']} {estudiante['apellido']} tiene {estudiante['edad']} años y estudia {nombre_corto_carrera}")
