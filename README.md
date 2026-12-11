# Energia

Calcula o consumo de energia elétrica da casa: para cada aparelho
(potência em W, horas de uso por dia, dias no mês) mostra o consumo em
**kWh/mês**, o **custo estimado** na conta de luz, o total, qual é o
maior vilão da conta e quanto dá para economizar usando 1h a menos por dia.

## Como rodar

```bash
python3 energia.py           # demonstração com aparelhos de exemplo
python3 energia.py --teste   # testes automáticos
```

O preço do kWh usado no cálculo fica na constante `PRECO_KWH` no início
do arquivo — ajuste para o valor da sua conta de luz. Só usa a biblioteca
padrão do Python.
