# models.py
from sqlalchemy import create_engine, Column, Integer, String, Date, Text, ForeignKey, TIMESTAMP
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship

# ------------------------------
# 1️⃣ Conexão com PostgreSQL
# ------------------------------
SQLALCHEMY_DATABASE_URL = "postgresql://beta_user:senha123@127.0.0.1:5432/medical_beta"

# Cria o engine de conexão
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Cria sessão
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base declarativa
Base = declarative_base()

# ------------------------------
# 2️⃣ Tabelas
# ------------------------------

# Pacientes
class Paciente(Base):
    __tablename__ = "pacientes"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(150), nullable=False)
    data_nascimento = Column(Date)
    sexo = Column(String(1))
    faixa_etaria = Column(String(20))

    exames = relationship("Exame", back_populates="paciente")
    sinais_vitais = relationship("SinaisVitais", back_populates="paciente")
    historico_medico = relationship("HistoricoMedico", back_populates="paciente")


# Exames
class Exame(Base):
    __tablename__ = "exames"
    id = Column(Integer, primary_key=True, index=True)
    paciente_id = Column(Integer, ForeignKey("pacientes.id"))
    tipo = Column(String(50))
    data_exame = Column(TIMESTAMP)
    resultado = Column(Text)

    paciente = relationship("Paciente", back_populates="exames")
    arquivos = relationship("ArquivoExame", back_populates="exame")


# Arquivos de exames
class ArquivoExame(Base):
    __tablename__ = "arquivos_exames"
    id = Column(Integer, primary_key=True, index=True)
    exame_id = Column(Integer, ForeignKey("exames.id"))
    nome_arquivo = Column(String(255))
    registro = Column(TIMESTAMP)

    exame = relationship("Exame", back_populates="arquivos")


# Sinais vitais
class SinaisVitais(Base):
    __tablename__ = "sinais_vitais"
    id = Column(Integer, primary_key=True, index=True)
    paciente_id = Column(Integer, ForeignKey("pacientes.id"))
    frequencia_cardiaca = Column(Integer)
    pressao_arterial = Column(String(20))
    temperatura = Column(String(10))
    registro = Column(TIMESTAMP)

    paciente = relationship("Paciente", back_populates="sinais_vitais")


# Histórico médico
class HistoricoMedico(Base):
    __tablename__ = "historico_medico"
    id = Column(Integer, primary_key=True, index=True)
    paciente_id = Column(Integer, ForeignKey("pacientes.id"))
    descricao = Column(Text)
    registro = Column(TIMESTAMP)

    paciente = relationship("Paciente", back_populates="historico_medico")

# ------------------------------
# 3️⃣ Função para criar tabelas
# ------------------------------
def init_db():
    Base.metadata.create_all(bind=engine)
