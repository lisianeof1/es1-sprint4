# Apoio (não são user stories da Sprint 4)

Versões mínimas de funcionalidades que **não** estão entre as US exigidas, mas sem as quais
as exigidas não podem ser testadas de ponta a ponta:

| Pasta | O que faz | Por que é necessária |
|---|---|---|
| `AL01_ver_estandes/` | Lista os estandes publicados com as vagas e os botões “Enviar currículo” e “Agendar bate-papo” | É o caminho do aluno até a AL.04 e a AL.06 (os templates da AL.06 já apontam para esta tela, endpoint `estandes`) |
| `OF01_aprovar_cadastros/` | Organização aprova ou rejeita estandes pendentes | O RE.01 deixa o estande “Pendente de aprovação”; AL.04 e AL.06 só funcionam com estande aprovado e publicado |
| `horarios_bate_papo/` | Representante cadastra os horários livres do estande | Pré-condição PC-5 da AL.06 (o RE.01 implementado não coleta horários) |

Não seguem diagramas: são código simples (rota + SQL + template).
