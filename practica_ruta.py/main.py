from DetalleBoleto import DetalleBoleto
from ruta import Ruta
from boleto import Boleto

def pedirDatosRuta():
    codigoRuta = input("Ingrese el código de la ruta: ")
    origen = input("Ingrese el origen de la ruta: ")
    destino = input("Ingrese el destino de la ruta: ")
    precioBase = float(input("Ingrese el precio base de la ruta: "))
    return Ruta(codigoRuta, origen, destino, precioBase)


def main():
    # DATOS DEL BOLETO
    fecha = input("Ingrese la fecha del boleto (00/00/0000): ")
    numeroBoleto = int(input("Ingrese el numero del boleto: "))
    dniCliente = input("Ingrese el DNI del cliente: ")

    # CREAR EL OBJETO BOLETO
    b = Boleto(fecha, numeroBoleto, dniCliente, "", 0, 0, [])

    # DATOS DE LA RUTA — USAR LO QUE VOS YA ARMÁS
    ruta_obj = pedirDatosRuta()

    # PEDIR CANTIDAD DE PASAJES
    cantidad = int(input("Ingrese cantidad de pasajes: "))

    # CREAR DETALLE
    detalle = DetalleBoleto(ruta_obj, cantidad)

    # AGREGAR DETALLE AL BOLETO
    b.agregarDetalles(detalle)

    # PROCESAR BOLETO
    b.asignarTipo()
    b.calcularTotal()

    # MOSTRAR
    b.mostrarBoleto()


main()
