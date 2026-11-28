"""Gera o index.html a partir de src/pagina.html, embutindo o logo vetorizado."""
import urllib.parse
from pathlib import Path

raiz = Path(__file__).parent
simbolo = (raiz / "src/logo-simbolo.d").read_text()
nome = (raiz / "src/logo-nome.d").read_text()
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-70 -70 382 390.5">'
       f'<path fill="#C50A10" fill-rule="evenodd" d="{simbolo}"/></svg>')
padrao = ("data:image/svg+xml," + urllib.parse.quote(svg, safe=' =:/-.,"')).replace('"', "'")
html = ((raiz / "src/pagina.html").read_text()
        .replace("{{MARK}}", simbolo).replace("{{WORD}}", nome).replace("{{PAT}}", padrao))
pagina = ('<!doctype html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n'
          '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
          '</head>\n<body>\n' + html + '\n</body>\n</html>\n')
(raiz / "index.html").write_text(pagina)
print("index.html gerado")
