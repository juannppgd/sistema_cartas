class carta:
    def __init__(self, palo, valor):
        self.palo = palo
        self.valor = valor
    def mostrar(self):

        raise NotImplementedError("Las subclases deben implementar este metodo")

class cartaNumerada(carta):
    def mostrar(self):
        return f"{self.valor} de {self.palo}"
class cartaEspecial(carta):
    def mostrar(self):
        nombres = {1: "As", 11: "Jota", 12: "Reina", 13: "Rey"}
        nombre = nombres.get(self.valor, "Especial")
        return f"{nombre} de {self.palo}"

def demo_cartas():

    cartas = [
        cartaNumerada("corazones", 7),
        cartaEspecial("picas", 1),
        cartaNumerada("diamantes", 10),
        cartaEspecial("treboles", 12)
    ]

    print("cartas:")
    for carta in cartas:
        print(carta.mostrar())

demo_cartas()