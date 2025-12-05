from src.pessoa import Pessoa


class Motoca:

    def __init__(self, potencia: int):
        self.potencia = potencia
        self.tempo = 0
        self.pessoa = None

    def getPessoa(self):
        return self.pessoa

    def getTempo(self):
        return self.tempo

    def getPotencia(self):
        return self.potencia

    def subir(self, pessoa: Pessoa):
        if self.pessoa is None:
            self.pessoa = pessoa
            return True
        return False

    def descer(self):
        if self.pessoa is not None:
            self.pessoa = None
            return True
        return False


    def colocarTempo(self, tempo: int):
        if tempo > 0:
            self.tempo += tempo
            return True
        else:
            return False

    def dirigir(self, tempo: int):
        if self.pessoa is None:
            return False
        if self.pessoa.getIdade() > 10:
            return False
        if self.tempo <= 0:
            return False
        if tempo <= self.tempo:
            self.tempo -= tempo
            return True
        self.tempo = 0
        return True

    def buzinar(self):
        if self.pessoa:
            potencia2 = ""
            i = 1
            for j in range(1, self.potencia + 1):
                potencia2 += "e"
                i += 1
            buzina = "P" + potencia2 + "m"
        else:
            buzina = ""
        return buzina
