# RE.01 — Cadastrar empresa

> COMO representante, QUERO cadastrar minha empresa em um estande virtual, preenchendo
> informações, vagas e materiais, PARA participar da feira.

Responsável: Juliana Andrade Buono (RA 845309)

## Arquitetura (MVC)

Mesmo padrão da OF.03 (`OF03-criar-feira`): um arquivo por classe do diagrama de classes de projeto.

```
impulso/
├── main.py                                # ponto de entrada (monta as dependências)
├── model/
│   ├── empresa.py, representante.py, estande.py, vaga.py, material.py   # «entity»
│   ├── dados_empresa.py, dados_representante.py, dados_estande.py       # «DTO»
│   ├── empresa_dao.py, representante_dao.py, feira_dao.py               # «DAO»
│   ├── status_cadastro.py, status_feira.py                              # «enumeration»
│   └── feira.py, dados_nova_feira.py, organizador.py                    # vindos da OF.03
├── controller/
│   └── cadastro_empresa_controller.py
└── view/
    └── cadastro_empresa_view.py
tests/
└── test_re01.py
```

### Como comparar com os diagramas

- Os métodos usam `snake_case` no Python e `camelCase` no diagrama
  (`validar_cnpj()` ↔ `validarCNPJ()`), como na OF.03.
- Cada atributo traz o nome do diagrama em comentário (`# - razaoSocial : String`).
- Cada chamada traz o número da mensagem do diagrama de sequência (`# 2.1.6`).

## Como executar

Requisitos: Python 3.8 ou superior (somente biblioteca padrão).

Na pasta que contém `impulso/`:

```bash
python -m impulso.main          # modo interativo
python -m impulso.main --demo   # 3 cenários prontos: dados inválidos, cadastro válido, e-mail repetido
python -m unittest -v           # testes
```

## Regras implementadas

- Só aparecem feiras "Agendada" ou "Em andamento"; outra feira é recusada (RN-2).
- Dados obrigatórios da empresa: razão social, nome fantasia, CNPJ, área de atuação, descrição,
  e-mail e telefone (RN-1).
- Dados obrigatórios do representante responsável: nome, cargo, e-mail e telefone (RN-1).
- O CNPJ é validado pelos dígitos verificadores (RN-4).
- O e-mail do representante não pode estar cadastrado em outra conta (RN-01 global).
- Se tudo estiver válido, empresa, representante e estande são salvos e o estande fica
  "Pendente de aprovação" até a Organização da Feira avaliar (RN-4 / OF.01).
- Se houver qualquer erro, nada é salvo e todos os erros são exibidos.

## Integração com as outras user stories

- `Feira` e `FeiraDAO` são os mesmos da OF.03; a RE.01 só acrescentou
  `buscar_por_status()` e `buscar_por_id()` ao `FeiraDAO`.
- `Representante` deve herdar de `Usuario` quando a U.02 (login) for integrada.
