import csv 

class Imovel:
    def __init__(self, tipo, valor_base):
        self.tipo = tipo
        self.valor_base = valor_base
        
    def calcular_aluguel(self):
        return self.valor_base
    
class Casa(Imovel):
    def __init__(self, dois_quartos, tem_garagem):
        super().__init__("Casa", 900.00)
        self.dois_quartos = dois_quartos
        self.tem_garagem = tem_garagem
        
    def calcular_aluguel(self):
        valor_aluguel = self.valor_base
        if self.dois_quartos:
            valor_aluguel += 250.00
        if self.tem_garagem:
            valor_aluguel += 300.00
        return valor_aluguel
    
class Apartamento(Imovel):
    def __init__(self, dois_quartos, tem_garagem, tem_crianca):
        super().__init__("Apartamento", 700.00)
        self.dois_quartos = dois_quartos
        self.tem_garagem = tem_garagem
        self.tem_crianca = tem_crianca
        
    def calcular_aluguel(self):
        valor_aluguel = self.valor_base
        if self.dois_quartos:
            valor_aluguel += 200.00
        if self.tem_garagem:
            valor_aluguel += 300.00
        if not self.tem_crianca:
            valor_aluguel *= 0.95
        return valor_aluguel
    
class Estudio(Imovel):
    def __init__(self, quer_estacionamento, vagas_extras):
        super().__init__("Estúdio", 1200.00)
        self.quer_estacionamento = quer_estacionamento
        self.vagas_extras = vagas_extras
        
    def calcular_aluguel(self):
        valor_aluguel = self.valor_base
        if self.quer_estacionamento:
            valor_aluguel += 250.00
            if self.vagas_extras:
                valor_aluguel += 60.00 * self.vagas_extras
        return valor_aluguel

class Orcamento:
    def __init__(self, imovel, numero_parcelas, taxa_contratual = 2000.00):
        self.imovel = imovel
        self.numero_parcelas = numero_parcelas
        self.taxa_contratual = taxa_contratual
        self.valor_aluguel = imovel.calcular_aluguel()
        
    def calcular_valor_total(self):
        valor_total = self.taxa_contratual / self.numero_parcelas
        return self.valor_aluguel + valor_total, valor_total, self.numero_parcelas
    
    def meses_aluguel(self):
        with open("aluguel_anual.csv", mode="w", newline="", encoding="utf-8-sig") as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow(["Meses", "Valor do Aluguel"])
            
            for mes in range(1, 13):
                escritor.writerow([f"Mês {mes}", f"{self.valor_aluguel:.2f}"])
                              
propriedade_tipo = input("Digite o tipo de imóvel: (Casa, Apartamento ou Estúdio): ").strip().lower()

while propriedade_tipo not in ["casa", "apartamento", "estudio", "estúdio"]:
    print("Tipo de imóvel inválido. Por favor, insira 'Casa', 'Apartamento' ou 'Estúdio'.")
    propriedade_tipo = input("Digite o imóvel correto: (Casa, Apartamento ou Estúdio): ").strip().lower() 

if propriedade_tipo == "casa":
    dois_quartos = input("Deseja adicionar dois quartos? (sim/não): ").strip().lower() == "sim"
    tem_garagem = input("Deseja adicionar garagem? (sim/não): ").strip().lower() == "sim"
    imovel_escolhido = Casa(dois_quartos, tem_garagem)
    
    print(f"Tipo de imóvel: {imovel_escolhido.tipo} - Valor de aluguel: R${imovel_escolhido.calcular_aluguel():.2f}")
    
elif propriedade_tipo == "apartamento":
    dois_quartos = input("Deseja adicionar dois quartos? (sim/não): ").strip().lower() == "sim"
    tem_garagem = input("Deseja adicionar garagem? (sim/não): ").strip().lower() == "sim"
    tem_crianca = input("Possui crianças? (sim/não): ").strip().lower() == "sim"
    imovel_escolhido = Apartamento(dois_quartos, tem_garagem, tem_crianca)
    
    print(f"Tipo de imóvel: {imovel_escolhido.tipo} - Valor de aluguel: R${imovel_escolhido.calcular_aluguel():.2f}")
    
elif propriedade_tipo in ["estudio", "estúdio"]:
    quer_estacionamento = input("Deseja adicionar estacionamento? (sim/não): ").strip().lower() == "sim"
    vagas_extras = 0
    
    if quer_estacionamento:
        vagas_extras = int(input("Quantas vagas extras você deseja? ").strip().lower())
        
    imovel_escolhido = Estudio(quer_estacionamento, vagas_extras)
        
    print(f"Tipo do imóvel: {imovel_escolhido.tipo} - Valor do aluguel: R${imovel_escolhido.calcular_aluguel():.2f}")

numero_parcelas = int(input("Informe o número de parcelas da taxa contratual: ").strip().lower())

while numero_parcelas not in [1, 2, 3, 4, 5]:
    print("Por favor, insira o número de parcelas da taxa contratual (1 a 5x): ")
    numero_parcelas = int(input("Digite a parcela da taxa contratual corretamente: (1 a 5x): ").strip().lower())
    
calcular_valores = Orcamento(imovel_escolhido, numero_parcelas)

total_mensal, valor_parcela, qtd_parcelas = calcular_valores.calcular_valor_total()

print(f"Imovel escolhido: {imovel_escolhido.tipo}")
print(f"Aluguel Mensal R$: {calcular_valores.valor_aluguel}")
print(f"Taxa contratual: {calcular_valores.taxa_contratual}")
print(f"Total mensal durante o parcelamento da taxa: R$ {total_mensal:.2f} valor da parcela - R$ {valor_parcela:.2f}, quantidade de parcelas: {qtd_parcelas} vezes")

calcular_valores.meses_aluguel()
print("Arquivo 'aluguel_anual.csv' gerado com sucesso!")
