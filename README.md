# Benefits Incident Response Lab

Projeto simulado de correção baseado em tipos de falha **publicamente documentados** em empresas de benefícios no Brasil (Alelo, Flash Benefícios e Pluxee/ex-Sodexo). Sem marca, assets, vínculo, dados reais ou exploração. Não afirma falha além das fontes citadas.

## Fontes públicas consultadas (17/12/2026)
- Alelo: débito após falha de comunicação e estorno tardio; falha em desbloqueio automático — Reclame Aqui.
  - https://www.reclameaqui.com.br/alelo/nao-recebi-o-estorno-do-meu-cartao-alelo-pod-apos-falha-e-a-propria-alelo-confirmar-o-erro_s440c6xYFQBmoh5C/
  - https://www.reclameaqui.com.br/alelo/meu-cartao-alelo-foi-bloqueado-e-nao-consigo-desbloquear_aHtuFrYHUCC6XW-4/
- Flash: oscilação do servidor de autorizações em 31/10 com recusas; falha de reconhecimento facial/validação — Reclame Aqui (resposta da empresa).
  - https://www.reclameaqui.com.br/flash-tecnologia-e-pagamentos/fui-obrigado-a-pagar-com-cartao-pessoal-por-falha-no-sistema-da-flash-beneficios_e6f90lzl8xUXxJaR/
  - https://www.reclameaqui.com.br/flash-tecnologia-e-pagamentos/nao-consigo-usar-meu-saldo-no-app-flash-beneficios-por-falha-no-reconhecimento-facial-e-validacao_VH3SNtXaKdbp6ftb/
- Pluxee (ex-Sodexo): acesso não autorizado em nov/2026, cancelamento preventivo de cartões virtuais, exposição de nome/CPF/número do cartão segundo a empresa; senhas/biometria não acessadas — imprensa.
  - https://mercadoeconsumo.com.br/30/11/2026/foodservice/pluxee-libera-criacao-de-novos-cartoes-virtuais-apos-cancelamentos-por-invasao-de-sistema/

## Correções simuladas
1. Débito sem venda concluída → autorização em duas fases + estorno automático idempotente com SLA.
2. Desbloqueio automático falho → reconciliação de status + fallback manual auditado.
3. Oscilação do autorizador → circuit breaker, fila offline, retry idempotente, status público.
4. Biometria falhando → fallback de validação assistida com prazo e trilha de auditoria.
5. Vazamento de dados de cartão → tokenização, minimização (sem CPF em claro), rotação/revogação em massa de cartões virtuais, comunicação ANPD/titulares.

## Rodar
```bash
python -m unittest discover -s tests -v
python src/demo.py
```

---
<!-- marca-iran-vilacas -->
### ✦ Marca do autor

<p align="center"><img src="https://raw.githubusercontent.com/IranVilacas/IranVilacas/main/assets/marca-iran.jpg" alt="Marca de Iran Vilacas" width="420"></p>

**Iran Vilacas** — Analista de Desenvolvimento Jr. | Sistemas de Informação  
[GitHub](https://github.com/IranVilacas) · [LinkedIn](https://www.linkedin.com/in/iran-vilacas-0ba99320a/) · Rio das Ostras/RJ, Brasil

> Construído com curiosidade, código e persistência. — **Iran Vilacas**
