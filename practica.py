listaArticulos = [
    [101,"Leche",250],
    [102,"Gaseosa",300],
    [103,"Fideos",150],
    [104,"Arroz",280],
    [105,"Vino",1200],
    [106,"Manteca",200],
    [107,"Lavandina",180],
    [108,"Detergente",460],
    [109,"Jabon en polvo",960],
    [110,"Galletas",600]
]

dictClientes = {
    20110425417:"Rodolfo Fernandez",
    30527419655:"Los Pollos Hnos",
    27289425478:"Andrea Pereira",
    33536549878:"Multimarca Repuestos",
    20291122568:"Luis Peric"
}
class factura:

    def __init__(self, fechaFactura="", numeroFactura=0, letraFactura="", totalFactura=0, montoIva=0, clienteFactura="", detallesFactura=None):
        self.fechaFactura = fechaFactura
        self.numeroFactura = numeroFactura
        self.letraFactura = letraFactura
        self.totalFactura = totalFactura
        self.montoIva = montoIva
        self.clienteFactura = clienteFactura
        self.detallesFactura = []


    def pedirDatosFactura(self):
        self.fechaFactura = input("Ingrese la fecha de la factura (dd/mm/aaaa): ")
        self.numeroFactura = int(input("Ingrese el número de factura: "))


    def solicitarCUIT(self):
        self.clienteFactura = input("Ingrese el CUIT del cliente: ")

        try:
            cuit_num = int(self.clienteFactura)
            prefijo = self.clienteFactura[0:2]

            if prefijo not in ("20", "27", "30", "33"):
                print("CUIT inválido (prefijo incorrecto)")
                self.clienteFactura = "Consumidor Final"
                return
            
            if cuit_num in dictClientes:
                self.clienteFactura = dictClientes[cuit_num]
            else:
                print("CUIT no encontrado, se asigna Consumidor Final")
                self.clienteFactura = "Consumidor Final"

        except ValueError:
            print("CUIT inválido, solo números")
            self.clienteFactura = "Consumidor Final"


    def solicitarArticulosFacturar(self):

        while True:
            codigo = input("Ingrese el código del artículo (0000 para finalizar): ")

            if codigo == "0000":
                print("Carga finalizada")
                break

            try:
                codigo = int(codigo)
            except ValueError:
                print("Solo debe ingresar números")
                continue

            articuloEncontrado = None
            for art in listaArticulos:
                if art[0] == codigo:
                    articuloEncontrado = art
                    break

            if articuloEncontrado is None:
                print("Código incorrecto")
                continue

            nombre = articuloEncontrado[1]
            precio = articuloEncontrado[2]

            try:
                cantidad = int(input("Ingrese cantidad: "))
            except ValueError:
                print("Cantidad inválida")
                continue

            subtotal = precio * cantidad

            self.detallesFactura.append({
                "codigo": codigo,
                "nombre": nombre,
                "cantidad": cantidad,
                "precio": precio,
                "subtotal": subtotal
            })

            print("Artículo agregado.")


    def asignarLetra(self):
        if self.clienteFactura == "Consumidor Final":
            self.letraFactura = "B"
            return

        cuit = str(input("Ingrese nuevamente el CUIT (solo prefijo): "))
        prefijo = cuit[:2]

        if prefijo in ("20", "27"):
            self.letraFactura = "B"
        elif prefijo in ("30", "33"):
            self.letraFactura = "A"
        else:
            self.letraFactura = "B"


    def calcularTotal(self):
        suma = 0
        for det in self.detallesFactura:
            suma += det["subtotal"]

        self.total_sin_iva = suma
        self.montoIva = suma * 0.21
        self.totalFactura = suma + self.montoIva


    def imprimirFactura(self):

        print("\n-------------------------------------------")
        print("                 FACTURA")
        print("-------------------------------------------")

        print("Fecha:   ", self.fechaFactura)
        print("Número:  ", self.numeroFactura)
        print("Letra:   ", self.letraFactura)
        print("Cliente: ", self.clienteFactura)
        print()

        print(f"{'Código':<10}{'Nombre':<20}{'Cant':<10}{'Precio':<10}{'Subtotal':<10}")

        for det in self.detallesFactura:
            print(f"{det['codigo']:<10}{det['nombre']:<20}{det['cantidad']:<10}{det['precio']:<10}{det['subtotal']:<10}")

        print("\nIVA:    ", self.montoIva)
        print("TOTAL:  ", self.totalFactura)
        print("-------------------------------------------\n")


        # ===== PROGRAMA PRINCIPAL =====

miFactura = factura("", 0, "", 0, 0, "", [])

# Pedir datos
miFactura.pedirDatosFactura()

# CUIT
miFactura.solicitarCUIT()

# Asignar letra
miFactura.asignarLetra()

# Cargar artículos
miFactura.solicitarArticulosFacturar()

# Calcular totales e IVA
miFactura.calcularTotal()

# Mostrar factura
miFactura.imprimirFactura()