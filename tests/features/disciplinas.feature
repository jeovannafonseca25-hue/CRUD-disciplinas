# language: pt

Funcionalidade: Gerenciamento de Disciplinas (CRUD)
  Como um administrador da instituição de ensino
  Eu quero gerenciar as disciplinas oferecidas
  Para manter o catálogo acadêmico atualizado

  Cenário: Criar uma disciplina com sucesso (CREATE)
    Dado que eu tenho os dados de uma nova disciplina de verão "Cálculo I"
    Quando eu executo a operação de criação
    Então a disciplina deve ser salva com sucesso no sistema

  Cenário: Falha ao criar disciplina sem dados obrigatórios (CREATE)
    Dado que eu tenho os dados de uma disciplina sem o "título"
    Quando eu executo a operação de criação
    Então o sistema deve retornar um erro de validação

  Cenário: Ler uma disciplina existente (READ)
    Dado que a disciplina "Física Básica" já está cadastrada com ID 1
    Quando eu busco pela disciplina com ID 1
    Então o sistema deve retornar os detalhes da disciplina "Física Básica"

  Cenário: Atualizar dados de uma disciplina (UPDATE)
    Dado que a disciplina "Programação" já está cadastrada com ID 2 e 30 vagas
    Quando eu atualizo o número de vagas para 40 da disciplina ID 2
    Então a disciplina no sistema deve refletir 40 vagas

  Cenário: Deletar uma disciplina existente (DELETE)
    Dado que a disciplina "História da Arte" já está cadastrada com ID 3
    Quando eu deleto a disciplina ID 3
    Então a disciplina não deve mais existir no sistema