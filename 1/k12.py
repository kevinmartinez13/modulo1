class Vehiculo:
    def __init__(self, marca, modelo, año):
        self.marca = marca
        self.modelo = modelo
        self.año = año
        self._encendido = False  

    def encender(self):
        self._encendido = True
        print(f"{self.marca} {self.modelo} encendido.")

    def apagar(self):
        self._encendido = False
        print(f"{self.marca} {self.modelo} apagado.")

    @property
    def estado(self):
        return "Encendido" if self._encendido else "Apagado"

    def __str__(self):
        return f"{self.marca} {self.modelo} ({self.año}) - Estado: {self.estado}"


class Automovil(Vehiculo):
    def __init__(self, marca, modelo, año, puertas):
        super().__init__(marca, modelo, año)
        self.puertas = puertas

    def __str__(self):
        return f"{super().__str__()} - Puertas: {self.puertas}"

class Motocicleta(Vehiculo):
    def __init__(self, marca, modelo, año, tipo):
        super().__init__(marca, modelo, año)
        self.tipo = tipo  

    def __str__(self):
        return f"{super().__str__()} - Tipo: {self.tipo}"


def describir_vehiculo(vehiculo):
    print(vehiculo)


class Taller:
    @staticmethod
    def servicio_general(vehiculo):
        print(f"Realizando servicio general a {vehiculo.marca} {vehiculo.modelo}.")


if __name__ == "__main__":
 
    auto1 = Automovil("Toyota", "Corolla", 2020, 4)
    moto1 = Motocicleta("Yamaha", "R1", 2022, "Deportiva")

  
    auto1.encender()
    moto1.encender()

  
    describir_vehiculo(auto1)
    describir_vehiculo(moto1)

   
    Taller.servicio_general(auto1)
    Taller.servicio_general(moto1)


    auto1.apagar()
    moto1.apagar()


    print(f"\n¿auto1 es instancia de Vehiculo? {isinstance(auto1, Vehiculo)}")
    print(f"auto1 tiene atributo 'puertas'? {hasattr(auto1, 'puertas')}")
    print(f"moto1 tiene atributo 'tipo'? {hasattr(moto1, 'tipo')}")
