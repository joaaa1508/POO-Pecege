# Classe base para as Pizzas
class Pizza:
    def preparar(self):
        print(f"Preparando a pizza de {self.sabor}")

# Subclasses concretas de Pizza
class PizzaCalabresa(Pizza):
    sabor = "Calabresa"

class PizzaMussarela(Pizza):
    sabor = "Mussarela"

class PizzaFrango(Pizza):
    sabor = "Frango"

# Classe abstrata da Pizzaria (criadora)
class Pizzaria:
    def criar_pizza(self, tipo: str) -> Pizza:
        raise NotImplementedError("O método criar_pizza deve ser implementado pelas subclasses")

    def pedir_pizza(self, tipo: str) -> Pizza:
        pizza = self.criar_pizza(tipo)
        pizza.preparar()
        return pizza

# Subclasses concretas de Pizzaria (fabricantes)
class PizzariaCentro(Pizzaria):
    def criar_pizza(self, tipo: str) -> Pizza:
        if tipo == "calabresa":
            return PizzaCalabresa()
        elif tipo == "mussarela":
            return PizzaMussarela()
        else:
            raise ValueError("Sabor indisponível na Pizzaria do Centro")

class PizzariaBairro(Pizzaria):
    def criar_pizza(self, tipo: str) -> Pizza:
        if tipo == "frango":
            return PizzaFrango()
        elif tipo == "mussarela":
            return PizzaMussarela()
        else:
            raise ValueError("Sabor indisponível na Pizzaria do Bairro")

# Cliente
if __name__ == "__main__":
    pizzaria = PizzariaCentro()
    pizza = pizzaria.pedir_pizza("calabresa")

    pizzaria_bairro = PizzariaBairro()
    pizza2 = pizzaria_bairro.pedir_pizza("frango")
