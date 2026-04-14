import pytest
from datetime import date
from pytest_bdd import scenarios, given, when, then
from app.crud import DisciplinaCRUD
from app.models import Disciplina

# Aponta para o arquivo na mesma pasta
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