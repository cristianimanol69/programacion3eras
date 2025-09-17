class empleado:
    def __init__(self, nombre, sueldo):
        self.nombre = nombre
        self.__sueldo = sueldo

    @property
    def sueldo(self):
        return self.__sueldo
    
    @sueldo.setter
    def sueldo(self,nuevo):
        self.__sueldo = nuevo

    def imprimir(self):
        print("nombre", self.nombre)
        print("sueldo", self.sueldo)
        self.paga_impuesto()

    def paga_impuesto(self):
        if self.sueldo > 3000:
            print("debe pagar impuestos")
        else:
            print("no paga impuestos")

lista_empleado = []

while True:
    print("menu")
    print("1.nombre del empleado")
    print("2.ingresar sueldo")
    print("3.mostrar datos")
    print("4.cambiarle el sueldo")
    print("5.eliminar empleado")
    print("6.salir")
    opcion = int(input("ingresa una opcion: "))

    if opcion == 1:
        nombre = input("ingresa el nombre del empleado:")
        empleado1 = empleado(nombre, sueldo=0)
        lista_empleado.append(empleado1)
        print("empleado agregado con sueldo 0.")

    if opcion == 2:
        nombre = input("ingresa el nombre del usuario: ")
        for lista in lista_empleado:
            if lista.nombre == nombre:
                sueldo = int(input("ingresa el sueldo del empleado: "))
                lista.sueldo = sueldo
                print("sueldo actualizado")
                break
        else:
            print("empleado no encontrado")

    if opcion == 3:
        if len(lista_empleado) == 0:
            print("No hay empleados registrados.")
        else:
            for emp in lista_empleado:
                print("------------------------------------------------------------------" )
                emp.imprimir()
                print("------------------------------------------------------------------" )


    if opcion == 4: 
        nombre = input("ingresa el nombre del empleado: ")
        for emp in lista_empleado:
            if emp.nombre == nombre:
                  print(f"nombre: {nombre}, sueldo: {sueldo}")

                  emp.sueldo = int(input("ingresa el sueldo actualizado: "))
                  print("sueldo actualizado")
                  break
            else:
                print("empleado no encontrado")
    

    elif opcion == 5:
        nombre = input("ingresa el nombre del empleado: ")
        for i, emp in enumerate(lista_empleado):
            if emp.nombre == nombre:
                print(f"nombre: {nombre}, sueldo: {sueldo}")

                confirmar = input("estas seguro de querer eliminar el empleado [s/n]: ")
                if confirmar.upper() == "S":
                    lista_empleado.pop(i)
                    print("EMPLEADO ELIMINADO CON EXITO")
                    break
                else:
                    print("empleado no eliminado")
                    break




    if opcion == 6:
        print("el programa se cerro gracias por usar el programa :)")
        break
