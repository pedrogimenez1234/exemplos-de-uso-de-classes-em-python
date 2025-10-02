class Controle:
    def __init__(self, cor, tamanho, marca, comprimento):
        self.cor = cor 
        self.tamanho = tamanho
        self.marca = marca
        self. comprimento = comprimento
        
    def passar_canal(self, botao):
        if botao == "+":
            print("Aumentar o volume")
        elif botao == "-":
            print("Diminuir o volume")

# Criando o objeto (instância)
controle_1 = Controle("preto", "12", "LG", "15")

# Chamando o método no objeto
controle_1.passar_canal("+")



