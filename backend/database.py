import os
import time

from sqlalchemy import create_engine
from sqlalchemy.exc import OperationalError
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:9626@localhost:5433/filaEstrutura",
)

# O engine é quem gerencia a conexão com o arquivo do banco
engine = create_engine(SQLALCHEMY_DATABASE_URL)


# --- BLOCO DE RETRY: AGUARDA O POSTGRES FICAR PRONTO ---
print("Conectando ao banco de dados PostgreSQL...")
for tentativa in range(10):  # Tenta até 10 vezes
    try:
        # Força uma conexão de teste para ver se o banco responde
        conexao_teste = engine.connect()
        conexao_teste.close()
        print("Conectado ao PostgreSQL com sucesso!")
        break
    except OperationalError:
        print(f"Banco de dados inicializando... Tentativa {tentativa + 1}/10. Aguardando 3 segundos.")
        time.sleep(3)
else:
    raise RuntimeError("Não foi possível conectar ao banco de dados após várias tentativas.")


SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Classe base que usaremos para criar nossas tabelas/modelos
Base = declarative_base()


def init_db():
    import model  # noqa: F401 — registra Historico_atendimento no metadata

    Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()