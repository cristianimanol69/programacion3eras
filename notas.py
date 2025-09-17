def nota_quices(codigo: str, nombre: str, nota1: int, nota2: int, nota3: int, nota4: int, nota5: int) -> str:
    medicion_maxima_promedio = 5
    max_nota = 100
    total_nota_sin_menor = 4
    calcular = 0

    if (nota1 < nota2 and nota1 < nota3 and nota1 < nota4 and nota1 < nota5):
        suma = nota2 + nota3 + nota4 + nota5
        nota_eliminada = nota1
    elif (nota2 <= nota1 and nota2 <= nota3 and nota2 <= nota4 and nota2 <= nota5):
        suma = nota1 + nota3 + nota4 + nota5
        nota_eliminada = nota2
    elif (nota3 <= nota1 and nota3 <= nota2 and nota3 <= nota4 and nota3 <= nota5):
        suma = nota1 + nota2 + nota4 + nota5
        nota_eliminada = nota3
    elif (nota4 <= nota1 and nota4 <= nota2 and nota4 <= nota3 and nota4 <= nota5):
        suma = nota1 + nota2 + nota3 + nota5
        nota_eliminada = nota4
    else:
        suma = nota1 + nota2 + nota3 + nota4
        nota_eliminada = nota5

    promedio = suma / total_nota_sin_menor
    promedio_ajustado = (promedio *5)/100

    return {"codigo": codigo, "nombre": nombre,"notas": [nota1, nota2, nota3, nota4, nota5], "promedio": promedio, "promedio_ajustado": promedio_ajustado, "nota_eliminada": nota_eliminada}
lista_notas = []

while True:
    print("menu")
    print("1.ingresar codigo del usuario")
    print("2. agregar notas de calif")
    print("3. mostrar datos ")
    print("4. eliminar un estudiante")
    print("5.salir")
    opcion = int(input("ingresa una opcion: "))

    if opcion == 1:
        codigo = int(input("ingresa el codigo: "))
        nombre = input("ingresa el nomnbre del usuario: ")
        print("codigo y nombre guardado")

    if opcion == 2:
        codigo = int(input("ingresa el codigo del estudiante: "))
        if codigo == "":
            print("primero debes ingresar el codigo (opcion 1)")
        else:
            print(f"nombre {nombre}")
            print("ingresa las notas del estudiante: ")
            nota1 = int(input("ingresa nota 1: "))
            nota2 = int(input("ingresa nota 2: "))
            nota3 = int(input("ingresa nota 3: "))
            nota4 = int(input("ingresa nota 4: "))
            nota5 = int(input("ingresa nota 5: "))
            notas_estudiante=nota_quices(codigo,nombre,nota1, nota2, nota3, nota4, nota5)
            lista_notas.append(notas_estudiante)
       
            print("notas guardadas")

            codigo = ""
            nombre = ""

    if opcion == 3:

        if len(lista_notas) == 0:
            print("debes ingresar el codigo y las 5 notas primero")
        else: 
            for est in lista_notas:           
                print("--------------------------------------------------")
                print(f"Código: {est['codigo']}")
                print(f"Nombre: {est['nombre']}")
                print(f"Notas: {est['notas']}")
                print(f"Promedio: {est['promedio']:.2f}")
                print(f"promedio ajustado {est['promedio_ajustado']:.2f}")
                print(f"Nota eliminada: {est['nota_eliminada']}")
                print("--------------------------------------------------")
    if opcion == 4:
        codigo = int(input("ingresa el codigo del alumno: "))
        for i,est in enumerate(lista_notas):
            if est["codigo"] == codigo:
                print("--------------------------------------------------")
                print(f"Código: {est['codigo']}")
                print(f"Nombre: {est['nombre']}")
                print(f"Notas: {est['notas']}")
                print(f"Promedio: {est['promedio']:.2f}")
                print(f"promedio ajustado {est['promedio_ajustado']:.2f}")
                print(f"Nota eliminada: {est['nota_eliminada']}")
                print("--------------------------------------------------")
                
                confirmar = input("estas seguro de eliminarlo [s/n]: ")
                if confirmar.lower() == "s":
                    lista_notas.pop(i)
                    print("estudiante eliminado")
                else:
                    print("el estudiante no se ha eliminado")    


    if opcion == 5:
        print("saliendo del programa...")
        break
