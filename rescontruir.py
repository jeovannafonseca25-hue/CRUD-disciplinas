import os
import shutil

# 1. Apaga a subpasta 'features' para acabar com a confusão de caminhos
if os.path.exists("tests/features"):
    shutil.rmtree("tests/features")

# 2. Cria o arquivo feature SEM acentos e com palavras-chave globais
feature_texto = """Feature: Gerenciamento de Disciplinas (CRUD)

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
"""

# 3. Cria o arquivo de testes mapeando exatamente as mesmas frases
test_texto = """import pytest
from datetime import date
from pytest_bdd import scenarios, given, when, then
from app.crud import DisciplinaCRUD
from app.models import Disciplina

# Agora ele busca o arquivo diretamente na mesma pasta!
scenarios('disciplinas.feature')

@pytest.fixture
def crud():
    return DisciplinaCRUD()

@pytest.fixture
def contexto():
    return {}

@given('que eu tenho os dados de uma nova disciplina de verao "Calculo I"')
def dados_nova_disciplina(contexto):
    contexto['nova_disciplina'] = Disciplina(
        id=10, titulo="Calculo I", data_inicio=date(2026, 1, 10),
        data_termino=date(2026, 2, 20), numero_vagas=50, e_verao=True
    )

@when('eu executo a operacao de criacao')
def executa_criacao(crud, contexto):
    try:
        resultado = crud.criar(contexto['nova_disciplina'])
        contexto['resultado'] = resultado
    except Exception as e:
        contexto['erro'] = e

@then('a disciplina deve ser salva com sucesso no sistema')
def verifica_salvamento(crud, contexto):
    assert contexto['resultado'].titulo == "Calculo I"
    assert 10 in crud.db

@given('que eu tenho os dados de uma disciplina sem o "titulo"')
def dados_disciplina_incompleta(contexto):
    contexto['nova_disciplina'] = Disciplina(
        id=11, titulo="", data_inicio=date(2026, 3, 1),
        data_termino=date(2026, 7, 1), numero_vagas=40, e_verao=False
    )

@then('o sistema deve retornar um erro de validacao')
def verifica_erro_validacao(contexto):
    assert 'erro' in contexto
    assert isinstance(contexto['erro'], ValueError)

@given('que a disciplina "Fisica Basica" ja esta cadastrada com ID 1')
def cadastra_fisica(crud):
    crud.criar(Disciplina(1, "Fisica Basica", date(2026, 3, 1), date(2026, 7, 1), 30, False))

@when('eu busco pela disciplina com ID 1')
def busca_disciplina(crud, contexto):
    contexto['resultado'] = crud.ler(1)

@then('o sistema deve retornar os detalhes da disciplina "Fisica Basica"')
def verifica_leitura(contexto):
    assert contexto['resultado'].titulo == "Fisica Basica"

@given('que a disciplina "Programacao" ja esta cadastrada com ID 2 e 30 vagas')
def cadastra_programacao(crud):
    crud.criar(Disciplina(2, "Programacao", date(2026, 3, 1), date(2026, 7, 1), 30, False))

@when('eu atualizo o numero de vagas para 40 da disciplina ID 2')
def atualiza_vagas(crud):
    crud.atualizar(2, {"numero_vagas": 40})

@then('a disciplina no sistema deve refletir 40 vagas')
def verifica_atualizacao(crud):
    assert crud.ler(2).numero_vagas == 40

@given('que a disciplina "Historia da Arte" ja esta cadastrada com ID 3')
def cadastra_historia(crud):
    crud.criar(Disciplina(3, "Historia da Arte", date(2026, 3, 1), date(2026, 7, 1), 20, False))

@when('eu deleto a disciplina ID 3')
def deleta_disciplina(crud):
    crud.deletar(3)

@then('a disciplina nao deve mais existir no sistema')
def verifica_delecao(crud):
    with pytest.raises(KeyError):
        crud.ler(3)
"""

# Salva os dois arquivos lado a lado na pasta tests
with open("tests/disciplinas.feature", "w", encoding="utf-8") as f:
    f.write(feature_texto)

with open("tests/test_disciplinas.py", "w", encoding="utf-8") as f:
    f.write(test_texto)

print("Estrutura blindada! Arquivos na mesma pasta e sem acentos.")