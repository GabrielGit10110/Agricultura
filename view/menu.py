from model.sensor import Sensor
from controller.decisor import AgroDecisor

class Menu:
    def __init__(self):
        self.qtdSensores = 0
        self.decisor = AgroDecisor()

    def show(self):
        while (self.qtdSensores < 1 or self.qtdSensores > 1000):
            self.qtdSensores = int(input("Digite a quantidade de sensores na fazenda (no minimo 1 no maximo 1000): "))
            if (self.qtdSensores < 1 or self.qtdSensores > 1000):
                print("Quantidade invalida de sensores, digite novamente...")

        while (self.qtdSensores > 0):
            entrada = input("Digite a temperatura em C°, a porcentagem de umidade (10, 20, 50) e se vai chover ou nao (0 nao ou 1 sim): ")
            # Para converter depois
            valoresString = entrada.split()

            temperatura = float(valoresString[0]) 
            umidade = float(valoresString[1])
            umidade = umidade / 100
            previsao = int(valoresString[2])

            sensor = Sensor(temperatura, umidade, previsao)
            self.decisor.verificarPrevisao(sensor)
            self.qtdSensores -= 1
