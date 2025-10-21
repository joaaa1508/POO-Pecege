import copy

# Classe Prototype base
class Configuracao:
    def __init__(self, ambiente):
        self.ambiente = ambiente
        self.banco_dados = {}
        self.cache = {}
        self.seguranca = {}
        self.logging = {}

    def clone(self):
        # Retorna uma cópia profunda (deep copy) da instância
        return copy.deepcopy(self)

    def __str__(self):
        return (f"Config[{self.ambiente}]: "
                f"DB={self.banco_dados['host']}, "
                f"NivelLog={self.logging['nivel']}, "
                f"SSL={self.seguranca['ssl']}")

# Criação de protótipos base
def criar_prototipo_base():
    base = Configuracao("base")
    base.banco_dados['driver'] = 'postgresql'
    base.banco_dados['charset'] = 'utf8'
    base.cache['tipo'] = 'redis'
    base.seguranca['ssl'] = True
    base.logging['nivel'] = 'INFO'
    return base

# Registro de protótipos
class RegistroPrototipos:
    def __init__(self):
        self._prototipos = {}

    def registrar(self, nome, prototipo):
        self._prototipos[nome] = prototipo

    def obter_clone(self, nome):
        prototipo = self._prototipos.get(nome)
        if not prototipo:
            raise ValueError(f"Protótipo '{nome}' não encontrado.")
        return prototipo.clone()

# Inicializa o registro e cria os protótipos de ambiente
registro = RegistroPrototipos()

# Base
base = criar_prototipo_base()

# Protótipo Dev
config_dev = base.clone()
config_dev.ambiente = "dev"
config_dev.banco_dados['host'] = 'localhost'
config_dev.banco_dados['debug'] = True
config_dev.logging['nivel'] = 'DEBUG'

# Protótipo Teste
config_teste = base.clone()
config_teste.ambiente = "teste"
config_teste.banco_dados['host'] = 'test-server'
config_teste.banco_dados['debug'] = True

# Protótipo Prod
config_prod = base.clone()
config_prod.ambiente = "prod"
config_prod.banco_dados['host'] = 'prod-server'
config_prod.banco_dados['debug'] = False
config_prod.seguranca['ssl'] = True

# Registra todos
registro.registrar("dev", config_dev)
registro.registrar("teste", config_teste)
registro.registrar("prod", config_prod)

# Cliente usa clones prontos, sem recriar toda a lógica
config_dev1 = registro.obter_clone("dev")
config_dev2 = registro.obter_clone("dev")
config_teste1 = registro.obter_clone("teste")
config_prod1 = registro.obter_clone("prod")

# Teste
print(config_dev1)
print(config_dev2)
print(config_teste1)
print(config_prod1)
