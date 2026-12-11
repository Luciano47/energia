#!/usr/bin/env python3
"""Energia - calculo de consumo de energia eletrica da casa.

Para cada aparelho: potencia (W), horas de uso por dia e dias no mes.
Calcula o consumo em kWh, o custo estimado na conta de luz e mostra
onde da para economizar.

Uso:
    python3 energia.py           # demonstracao com aparelhos de exemplo
    python3 energia.py --teste   # roda os testes automaticos
"""
import sys

# preco medio aproximado do kWh residencial (R$) - ajuste para a sua conta
PRECO_KWH = 0.85


class Aparelho:
    def __init__(self, nome, potencia_w, horas_dia, dias_mes=30):
        if potencia_w <= 0 or horas_dia < 0 or dias_mes <= 0:
            raise ValueError("potencia, horas e dias devem ser positivos")
        self.nome = nome
        self.potencia_w = potencia_w
        self.horas_dia = horas_dia
        self.dias_mes = dias_mes

    def consumo_kwh_mes(self):
        """kWh no mes = (W / 1000) * horas por dia * dias no mes."""
        return (self.potencia_w / 1000) * self.horas_dia * self.dias_mes

    def custo_mes(self, preco_kwh=PRECO_KWH):
        return self.consumo_kwh_mes() * preco_kwh


def aparelhos_exemplo():
    return [
        Aparelho("Chuveiro eletrico", 5500, 0.5),       # 30 min/dia
        Aparelho("Geladeira", 150, 24),
        Aparelho("Ar-condicionado", 1200, 6),
        Aparelho("TV", 100, 5),
        Aparelho("Maquina de lavar", 500, 1, dias_mes=12),
        Aparelho("Lampadas LED (6)", 60, 6),
        Aparelho("Computador", 300, 4),
    ]


def relatorio(aparelhos, preco_kwh=PRECO_KWH):
    ordenados = sorted(aparelhos, key=lambda a: a.custo_mes(preco_kwh),
                       reverse=True)
    total_kwh = sum(a.consumo_kwh_mes() for a in aparelhos)
    total_custo = sum(a.custo_mes(preco_kwh) for a in aparelhos)

    linhas = [f"Preco do kWh usado: R$ {preco_kwh:.2f}", "",
              f"{'Aparelho':<24} {'kWh/mes':>9} {'Custo/mes':>11}"]
    for a in ordenados:
        linhas.append(f"{a.nome:<24} {a.consumo_kwh_mes():>9.1f} "
                      f"R$ {a.custo_mes(preco_kwh):>8.2f}")
    linhas.append("-" * 46)
    linhas.append(f"{'TOTAL':<24} {total_kwh:>9.1f} R$ {total_custo:>8.2f}")

    maior = ordenados[0]
    linhas.append("")
    linhas.append(f"Maior vilao da conta: {maior.nome} "
                  f"(R$ {maior.custo_mes(preco_kwh):.2f}/mes).")
    # economia: reduzir 1h/dia do maior consumidor (se usa mais de 1h)
    if maior.horas_dia > 1:
        economia = Aparelho(maior.nome, maior.potencia_w, 1,
                            maior.dias_mes).custo_mes(preco_kwh)
        linhas.append(f"Usar 1h a menos por dia economiza "
                      f"R$ {economia:.2f}/mes (R$ {economia * 12:.2f}/ano).")
    return "\n".join(linhas), total_kwh, total_custo


def teste():
    chuveiro = Aparelho("Chuveiro", 5500, 0.5)
    assert abs(chuveiro.consumo_kwh_mes() - 82.5) < 1e-9
    assert abs(chuveiro.custo_mes(1.0) - 82.5) < 1e-9
    tv = Aparelho("TV", 100, 5)
    assert abs(tv.consumo_kwh_mes() - 15.0) < 1e-9
    texto, total_kwh, total_custo = relatorio(aparelhos_exemplo())
    assert total_kwh > 0 and total_custo > 0
    assert "TOTAL" in texto and "Ar-condicionado" in texto
    try:
        Aparelho("Invalido", 0, 1)
        raise AssertionError("deveria ter dado erro")
    except ValueError:
        pass
    print("OK - energia.py: todos os testes passaram")


if __name__ == "__main__":
    if "--teste" in sys.argv:
        teste()
    else:
        print("=== Consumo de energia eletrica (exemplo) ===")
        print(relatorio(aparelhos_exemplo())[0])
