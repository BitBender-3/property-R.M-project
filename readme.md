# Sistema de Orçamento de Aluguel Imobiliário

Aplicação de linha de comando (CLI) desenvolvida em **Python** com **Programação Orientada a Objetos (POO)** para calcular orçamentos de locação residencial, gerenciar o parcelamento da taxa contratual e exportar a projeção de 12 meses para planilha `.csv`.

## Funcionalidades

- **Cálculo automatizado de aluguel** por categoria de imóvel (`Casa`, `Apartamento` e `Estúdio`) considerando adicionais e regras de desconto.
- **Validação de entradas no terminal**, aceitando apenas tipos de imóveis válidos (com ou sem acentuação) e parcelamento entre 1x e 5x.
- **Gestão da taxa contratual** (`R$ 2.000,00`) com cálculo isolado das parcelas e exibição do valor mensal combinado durante o período de parcelamento.
- **Exportação para CSV** (`aluguel_anual.csv`) com codificação `utf-8-sig` (compatível com acentos no Microsoft Excel) contendo os 12 meses do contrato.

## Regras de Negócio

| Tipo de Imóvel | Valor Base | Adicionais Disponíveis | Regras Especiais |
| :--- | :--- | :--- | :--- |
| **Casa** | R$ 900,00 | • Dois quartos: + R$ 250,00<br>• Garagem: + R$ 300,00 | — |
| **Apartamento** | R$ 700,00 | • Dois quartos: + R$ 200,00<br>• Garagem: + R$ 300,00 | • **5% de desconto** no valor do aluguel caso não possua crianças |
| **Estúdio** | R$ 1.200,00 | • Estacionamento: + R$ 250,00<br>• Vagas extras: + R$ 60,00 por vaga adicional | • Vagas extras habilitadas apenas ao contratar o estacionamento |

- **Taxa Contratual:** valor fixo de **R$ 2.000,00**, parcelável de **1x a 5x**.
- **Relatório Anual:** projeção mensal fixa referente aos **12 meses** de contrato.

## Arquitetura POO

O sistema aplica **herança**, **polimorfismo** e **composição**:

- `Imovel` *(Classe Base)*: define os atributos `tipo` e `valor_base`, além do método `calcular_aluguel()`.
- `Casa(Imovel)`: herda de `Imovel` e sobrescreve `calcular_aluguel()` somando os adicionais de quartos e garagem.
- `Apartamento(Imovel)`: herda de `Imovel` e sobrescreve `calcular_aluguel()` aplicando adicionais e o desconto de 5% quando não há crianças.
- `Estudio(Imovel)`: herda de `Imovel` e sobrescreve `calcular_aluguel()` calculando o estacionamento e a quantidade de vagas extras.
- `Orcamento`: recebe uma instância de `Imovel` (composição) e o número de parcelas, calculando o parcelamento da taxa (`calcular_valor_total()`) e gerando a planilha (`meses_aluguel()`).

## Tecnologias Utilizadas

- **Python 3**
- Módulo nativo **`csv`**

## Como Executar

1. Certifique-se de ter o **Python 3** instalado.
2. Clone o repositório e acesse a pasta do projeto:
   ```bash
   git clone [https://github.com/BitBender-3/property-R.M-project.git](https://github.com/BitBender-3/property-R.M-project.git)
   cd property-rmi
   ```
3. Execute o programa no terminal:
   ```bash
   python property_rmi.py
   ```
4. Informe o tipo de imóvel, os adicionais desejados e a quantidade de parcelas (1 a 5). Ao final, o arquivo `aluguel_anual.csv` será salvo no diretório atual.

## Exemplo de Execução

**Terminal:**
```text
Digite o tipo de imóvel: (Casa, Apartamento ou Estúdio): apartamento
Deseja adicionar dois quartos? (sim/não): sim
Deseja adicionar garagem? (sim/não): não
Possui crianças? (sim/não): não
Tipo de imóvel: Apartamento - Valor de aluguel: R$855.00
Informe o número de parcelas da taxa contratual: 4
Imovel escolhido: Apartamento
Aluguel Mensal R$: 855.0
Taxa contratual: 2000.0
Total mensal durante o parcelamento da taxa: R$ 1355.00 valor da parcela - R$ 500.00, quantidade de parcelas: 4 vezes
Arquivo 'aluguel_anual.csv' gerado com sucesso!
```

**Saída no `aluguel_anual.csv`:**
```csv
Meses,Valor do Aluguel
Mês 1,855.00
Mês 2,855.00
...
Mês 12,855.00
```

## Autor

**Enzo Almeida**
GitHub: [@BitBender-3](https://github.com/BitBender-3)