import json
import datetime

class Processo:
    def __init__(self, numero, cliente, descricao):
        self.numero = numero
        self.cliente = cliente
        self.descricao = descricao
        self.andamento = []

    def adicionar_andamento(self, descricao):
        self.andamento.append({'descricao': descricao, 'data': datetime.date.today().strftime('%d/%m/%Y')})

    def gerar_relatorio(self):
        relatorio = {'numero': self.numero, 'cliente': self.cliente, 'descricao': self.descricao, 'andamento': self.andamento}
        return relatorio

def main():
    processo = Processo('12345', 'Joao Doe', 'Ação de indenização')
    processo.adicionar_andamento('Petição inicial protocolada')
    processo.adicionar_andamento('Réu citado')
    relatorio = processo.gerar_relatorio()
    print(json.dumps(relatorio, indent=4))

if __name__ == '__main__':
    main()