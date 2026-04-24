from model.sensor import Sensor

class AgroDecisor:
    def regar(self):
        print("REGAR")

    def naoRegar(self):
        print("NAO REGAR")

    def checagemGeral(self, sensor):
        if (sensor.temperaturaAtual > 30.0 and sensor.umidadeSolo < 0.5):
            self.regar()
        else:
            self.naoRegar()

    def verificarPrevisao(self, sensor):
        if (sensor.previsaoChuva == 1):
            self.naoRegar()
        else:
            self.checagemGeral(sensor)

