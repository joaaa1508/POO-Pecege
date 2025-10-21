from abc import ABC, abstractmethod

# === Produtos Abstratos ===
class Header(ABC):
    @abstractmethod
    def renderizar(self):
        pass

class Body(ABC):
    @abstractmethod
    def renderizar(self, dados):
        pass


# === Produtos Concretos (CSV) ===
class HeaderCSV(Header):
    def renderizar(self):
        return "id,nome,valor\n"

class BodyCSV(Body):
    def renderizar(self, dados):
        return f"1,{dados['nome']},{dados['valor']}\n"


# === Produtos Concretos (PDF) ===
class HeaderPDF(Header):
    def renderizar(self):
        return "[PDF Header]\n"

class BodyPDF(Body):
    def renderizar(self, dados):
        return f"Nome: {dados['nome']} | Valor: {dados['valor']}\n"


# === Fábrica Abstrata ===
class RelatorioFactory(ABC):
    @abstractmethod
    def criar_header(self) -> Header:
        pass

    @abstractmethod
    def criar_body(self) -> Body:
        pass


# === Fábricas Concretas ===
class CSVFactory(RelatorioFactory):
    def criar_header(self) -> Header:
        return HeaderCSV()

    def criar_body(self) -> Body:
        return BodyCSV()


class PDFFactory(RelatorioFactory):
    def criar_header(self) -> Header:
        return HeaderPDF()

    def criar_body(self) -> Body:
        return BodyPDF()


# === Código Cliente ===
def gerar_relatorio(factory: RelatorioFactory, dados: dict):
    header = factory.criar_header()
    body = factory.criar_body()
    relatorio = header.renderizar() + body.renderizar(dados)
    return relatorio


# Exemplo de uso
dados = {'nome': 'Produto A', 'valor': 100}

# Cliente escolhe a fábrica, sem conhecer os detalhes internos
formato = "PDF"

if formato == "CSV":
    factory = CSVFactory()
elif formato == "PDF":
    factory = PDFFactory()
else:
    raise ValueError("Formato não suportado.")

relatorio = gerar_relatorio(factory, dados)
print(relatorio)
