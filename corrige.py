texto = """Feature: Gerenciamento de Disciplinas (CRUD)
  Como um administrador da instituição de ensino
  Eu quero gerenciar as disciplinas oferecidas
  Para manter o catálogo acadêmico atualizado

  Scenario: Criar uma disciplina com sucesso (CREATE)
    Given que eu tenho os dados de uma nova disciplina de verão "Cálculo I"
    When eu executo a operação de criação
    Then a disciplina deve ser salva com sucesso no sistema

  Scenario: Falha ao criar disciplina sem dados obrigatórios (CREATE)
    Given que eu tenho os dados de uma disciplina sem o "título"
    When eu executo a operação de criação
    Then o sistema deve retornar um erro de validação

  Scenario: Ler uma disciplina existente (READ)
    Given que a disciplina "Física Básica" já está cadastrada com ID 1
    When eu busco pela disciplina com ID 1
    Then o sistema deve retornar os detalhes da disciplina "Física Básica"

  Scenario: Atualizar dados de uma disciplina (UPDATE)
    Given que a disciplina "Programação" já está cadastrada com ID 2 e 30 vagas
    When eu atualizo o número de vagas para 40 da disciplina ID 2
    Then a disciplina no sistema deve refletir 40 vagas

  Scenario: Deletar uma disciplina existente (DELETE)
    Given que a disciplina "História da Arte" já está cadastrada com ID 3
    When eu deleto a disciplina ID 3
    Then a disciplina não deve mais existir no sistema
"""

with open("tests/features/disciplinas.feature", "w", encoding="utf-8") as f:
    f.write(texto)

print("Arquivo gerado no padrão global (Inglês/Português)!")