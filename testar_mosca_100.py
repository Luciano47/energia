from mosca_seguranca import MoscaSeguranca
ok = 0
for i in range(50):  # normal: mosca invisivel
    if MoscaSeguranca().vigiar(f"equipe{i}", "atendimento normal") is None: ok += 1
for acao in ["golpe pix", "invasao banco exposto", "exploit prontuario sem permissao",
             "senha por telefone", "porta bloqueada exame sem autorizacao"] * 10:
    if MoscaSeguranca().vigiar("estranho", acao) == "BLOQUEIO IMEDIATO": ok += 1
print(f"{ok}/100"); assert ok == 100
