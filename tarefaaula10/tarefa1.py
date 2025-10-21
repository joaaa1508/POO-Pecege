class Logger:
    _instancia = None
    _arquivo_log = None

    def __new__(cls, arquivo_log):
        # Se ainda não existe instância, cria uma
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            cls._arquivo_log = arquivo_log
        else:
            # Se já existe e o arquivo for diferente, impede alteração
            if arquivo_log != cls._arquivo_log:
                raise ValueError(f"O arquivo de log já foi definido como '{cls._arquivo_log}' e não pode ser alterado.")
        return cls._instancia

    def log(self, mensagem):
        with open(self._arquivo_log, 'a') as f:
            f.write(f"[LOG] {mensagem}\n")

# Módulo A
logger_a = Logger("meu_app.log")
logger_a.log("Iniciando Módulo A")

# Módulo B
logger_b = Logger("meu_app.log")
logger_b.log("Iniciando Módulo B")

# Teste de igualdade
print(f"Objetos são iguais? {id(logger_a) == id(logger_b)}")
