from abc import ABC, abstractmethod

# === Interface Builder ===
class DocumentoBuilder(ABC):
    @abstractmethod
    def adicionar_titulo(self, titulo): pass

    @abstractmethod
    def adicionar_paragrafo(self, texto): pass

    @abstractmethod
    def adicionar_lista(self, itens): pass

    @abstractmethod
    def obter_resultado(self): pass


# === Implementação concreta: HTML ===
class HTMLBuilder(DocumentoBuilder):
    def __init__(self):
        self._partes = []

    def adicionar_titulo(self, titulo):
        self._partes.append(f"<h1>{titulo}</h1>\n")

    def adicionar_paragrafo(self, texto):
        self._partes.append(f"<p>{texto}</p>\n")

    def adicionar_lista(self, itens):
        if itens:
            self._partes.append("<ul>\n")
            for item in itens:
                self._partes.append(f"  <li>{item}</li>\n")
            self._partes.append("</ul>\n")

    def obter_resultado(self):
        return "".join(self._partes)


# === Implementação concreta: Texto Simples ===
class TextoBuilder(DocumentoBuilder):
    def __init__(self):
        self._partes = []

    def adicionar_titulo(self, titulo):
        self._partes.append(f"{titulo.upper()}\n")

    def adicionar_paragrafo(self, texto):
        self._partes.append(f"{texto}\n")

    def adicionar_lista(self, itens):
        if itens:
            for item in itens:
                self._partes.append(f"- {item}\n")

    def obter_resultado(self):
        return "".join(self._partes)


# === Diretor ===
class Diretor:
    def __init__(self, builder: DocumentoBuilder):
        self._builder = builder

    def construir_relatorio_padrao(self, titulo, paragrafos, itens_lista):
        self._builder.adicionar_titulo(titulo)
        for p in paragrafos:
            self._builder.adicionar_paragrafo(p)
        self._builder.adicionar_lista(itens_lista)
        return self._builder.obter_resultado()


# === Cliente ===
titulo = "Relatório Mensal"
paragrafos = ["Este é o primeiro parágrafo.", "Este é o segundo."]
itens = ["Item A", "Item B"]

# Usando HTMLBuilder
html_builder = HTMLBuilder()
diretor_html = Diretor(html_builder)
html = diretor_html.construir_relatorio_padrao(titulo, paragrafos, itens)
print("=== Documento HTML ===")
print(html)

# Usando TextoBuilder
texto_builder = TextoBuilder()
diretor_texto = Diretor(texto_builder)
texto = diretor_texto.construir_relatorio_padrao(titulo, paragrafos, itens)
print("\n=== Documento Texto Simples ===")
print(texto)
