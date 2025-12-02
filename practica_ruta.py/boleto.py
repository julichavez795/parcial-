import DetalleBoleto
class boleto:
    def __init__(self,fecha,numeroBoleto,dniCliente,tipoBoleto,montoIva,total,listaDetalles):
        self.fecha = str(fecha)
        self.numeroBoleto = int(numeroBoleto)
        self.dniCliente = str(dniCliente)
        self.tipoBoleto = str(tipoBoleto)
        self.montoIva= float(montoIva)
        self.total = float(total)
        self.listaDetalles = []

    def agregarDetalles(self,detalle,ruta_obj,cantidad):
        detalle = detalleBoleto(ruta_obj,cantidad)
        detalle.subtotal = detalle.calcularSubtotal()
        self.listaDetalles.append(detalle)

    
    def calcularTotal(self):
        sumasubtotales = 0
        for detalle in self.listaDetalles:
            sumasubtotales += detalle.subtotal

        if self.tipoBoleto == "Común":
            self.montoIva = sumasubtotales * 0.21
        elif self.tipoBoleto == "Empresa":
            self.montoIva = 0
    

    def asignarTipo(self):
        if self.dniCliente == "20" or "27":
            self.tipoBoleto = "Comun"
        elif self.dniCliente == "30" or "33":
            self.tipoBoleto = "Empresa"

    def mostrarBoleto(self):
        print("Fecha: ",self.fecha)
        print("Número de Boleto: ",self.numeroBoleto)
        print("Dni del Cliente: ",self.dniCliente)
        print("Tipo de Boleto: ",self.tipoBoleto)
        print("Monto IVA: ",self.montoIva)
        print("Total: ",self.total)


b = boleto("",0,"","",0,0,[])
b.agregarDetalles("","",0)
b.calcularTotal()
b.asignarTipo()
b.mostrarBoleto()