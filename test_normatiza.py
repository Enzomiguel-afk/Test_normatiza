import pytest
from playwright.sync_api import expect

TEXTO = "Este trabalho foi feito como teste."

# Antes do yield abre um documento em branco e depois apaga o documento, mesmo se o teste falhar
@pytest.fixture
def editor(page):
    page.goto("https://normatizabrasil.com/editor")
    page.get_by_role("button", name="Documento em branco").click()

    yield page

    resposta = page.request.delete(
        "https://normatizabrasil.com/documents",
        headers={"X-Normatiza-Request": "1"},
    )
    assert resposta.ok, "O documento não foi apagado"


# 1º Teste: Botão da página inicial abre o editor
def test_botao_inicio(page):
    page.goto("https://normatizabrasil.com")

    botao = page.get_by_role("link", name="Começar grátis").first
    botao.click()

    titulo = page.get_by_role("heading", name="Tela inicial")
    expect(titulo).to_be_visible()


# 2º Teste: Ver se o contador mostra quantas palavras foram escritas
def test_contar(editor):
    folha = editor.locator("#page > p").first
    folha.fill(TEXTO)

    contador = editor.get_by_text("6 palavras")
    expect(contador).to_be_visible()


# 3º Teste: A norma ABNT mostra a fonte e as margens certas
def test_abnt(editor):
    folha = editor.locator("#page > p").first
    folha.fill(TEXTO)

    botao_abnt = editor.get_by_role("button", name="ABNT", exact=True)
    botao_abnt.click()

    regras = editor.locator("#currentDetail")
    expect(regras).to_contain_text("Arial 12 pt, espaçamento 1,5")
    expect(regras).to_contain_text("margens 3/2/3/2 cm")


# 4º Teste: Trocar de ABNT para APA muda a fonte e não apaga o texto
def test_trocar_apa(editor):
    folha = editor.locator("#page > p").first
    folha.fill(TEXTO)

    botao_abnt = editor.get_by_role("button", name="ABNT", exact=True)
    botao_abnt.click()

    regras = editor.locator("#currentDetail")
    expect(regras).to_contain_text("Arial 12 pt")

    botao_apa = editor.get_by_role("button", name="APA (7ª edição)", exact=True)
    botao_apa.click()
    expect(regras).to_contain_text("Times New Roman 12 pt, espaçamento 2,0")

    documento = editor.locator("#page")
    expect(documento).to_contain_text(TEXTO)


# 5º Teste: O texto continua salvo depois de recarregar a página
def test_documento_salvo(editor):
    folha = editor.locator("#page > p").first
    folha.fill(TEXTO)

    botao_abnt = editor.get_by_role("button", name="ABNT", exact=True)
    botao_abnt.click()

    # Espera o documento aparecer na lista
    lista_lateral = editor.locator("#sidebarDocList")
    expect(lista_lateral).to_contain_text(TEXTO)

    editor.reload()

    primeiro_documento = editor.locator("#docList .doc-row").first
    primeiro_documento.locator("button").first.click()

    documento = editor.locator("#page")
    expect(documento).to_contain_text(TEXTO)
