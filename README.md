# Test_normatiza

[Português](#português) | [English](#english)

## Português

Testes automatizados do [Normatiza](https://normatizabrasil.com), um editor online que formata trabalhos acadêmicos nas normas ABNT, APA e outras.

Os testes abrem o site em um navegador, clicam nos botões e escrevem um texto, como uma pessoa faria. No final, conferem se tudo funcionou.

### O que é testado

| Teste | O que confere |
| --- | --- |
| `test_botao_inicio` | O botão da página inicial abre o editor |
| `test_contar` | O contador mostra quantas palavras foram escritas |
| `test_abnt` | A norma ABNT mostra a fonte, o espaçamento e as margens certas |
| `test_trocar_apa` | Trocar de ABNT para APA muda a fonte e não apaga o texto |
| `test_documento_salvo` | O texto continua salvo depois de recarregar a página |

### Tecnologias

- Python
- Pytest
- Playwright

### Como instalar

Com o Python instalado, rode:

```bash
python -m pip install pytest-playwright
python -m playwright install chromium
```

### Como rodar

```bash
python -m pytest test_normatiza.py
```

Para ver o navegador abrindo e clicando:

```bash
python -m pytest test_normatiza.py --headed --slowmo 400
```

### Observação

Os testes usam o site real. Quatro deles criam um documento, que é apagado no final, mesmo se o teste falhar.

## English

Automated tests for [Normatiza](https://normatizabrasil.com), an online editor that formats academic papers in ABNT (the Brazilian standard), APA and other styles.

The tests open the website in a browser, click the buttons and write a text, like a person would do. At the end, they check if everything worked.

### What is tested

| Test | What it checks |
| --- | --- |
| `test_botao_inicio` | The button on the home page opens the editor |
| `test_contar` | The counter shows how many words were written |
| `test_abnt` | The ABNT style shows the correct font, spacing and margins |
| `test_trocar_apa` | Changing from ABNT to APA changes the font and keeps the text |
| `test_documento_salvo` | The text is still saved after the page is reloaded |

### Technologies

- Python
- Pytest
- Playwright

### How to install

With Python installed, run:

```bash
python -m pip install pytest-playwright
python -m playwright install chromium
```

### How to run

```bash
python -m pytest test_normatiza.py
```

To see the browser open and click:

```bash
python -m pytest test_normatiza.py --headed --slowmo 400
```

### Note

The tests use the real website. Four of them create a document, which is deleted at the end, even if the test fails.
