Feature: Gerenciamento de Disciplinas (CRUD)

  Scenario: Criar uma disciplina com sucesso (CREATE)
    Given que eu tenho os dados de uma nova disciplina de verao "Calculo I"
    When eu executo a operacao de criacao
    Then a disciplina deve ser salva com sucesso no sistema

  Scenario: Falha ao criar disciplina sem dados obrigatorios (CREATE)
    Given que eu tenho os dados de uma disciplina sem o "titulo"
    When eu executo a operacao de criacao
    Then o sistema deve retornar um erro de validacao

  Scenario: Ler uma disciplina existente (READ)
    Given que a disciplina "Fisica Basica" ja esta cadastrada com ID 1
    When eu busco pela disciplina com ID 1
    Then o sistema deve retornar os detalhes da disciplina "Fisica Basica"

  Scenario: Atualizar dados de uma disciplina (UPDATE)
    Given que a disciplina "Programacao" ja esta cadastrada com ID 2 e 30 vagas
    When eu atualizo o numero de vagas para 40 da disciplina ID 2
    Then a disciplina no sistema deve refletir 40 vagas

  Scenario: Deletar uma disciplina existente (DELETE)
    Given que a disciplina "Historia da Arte" ja esta cadastrada com ID 3
    When eu deleto a disciplina ID 3
    Then a disciplina nao deve mais existir no sistema