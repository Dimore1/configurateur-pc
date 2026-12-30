from sqlalchemy import Column, Integer, String, Float, ForeignKey
from database import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer,primary_key = True)
    name = Column(String, nullable = False)
    category = Column(String, nullable = False)
    brand = Column(String)
    image_url = Column(String)
    ean = Column(String)
    mpn = Column(String)
    __mapper_args__ = {"polymorphic_on": category}


class Cpu(Product):
    __tablename__ = "cpus"

    id = Column(Integer, ForeignKey("products.id"), primary_key=True)
    socket = Column(String, nullable=False)  # ex: "AM5", "LGA1700"
    tdp = Column(Integer)  # consommation en watts
    price = Column(Float)  # prix en euros
    __mapper_args__ = {"polymorphic_identity": "cpu"}


class Motherboard(Product):
    __tablename__ = "motherboards"

    id = Column(Integer, ForeignKey("products.id"), primary_key=True)
    socket = Column(String, nullable=False)  # doit correspondre au CPU
    ram_type = Column(String, nullable=False)  # "DDR4" ou "DDR5 ou DDR4,DDR5"
    format = Column(String, nullable=False)  # "ATX", "mATX", "ITX"
    max_ram_slots = Column(Integer)
    price = Column(Float)
    __mapper_args__ = {"polymorphic_identity": "motherboard"}


class Ram(Product):
    __tablename__ = "rams"

    id = Column(Integer, ForeignKey("products.id"), primary_key=True)
    type = Column(String, nullable=False)  # "DDR4" ou "DDR5"
    capacity_gb = Column(Integer)
    speed_mhz = Column(Integer)
    price = Column(Float)
    __mapper_args__ = {"polymorphic_identity": "ram"}


class Gpu(Product):
    __tablename__ = "gpus"

    id = Column(Integer, ForeignKey("products.id"), primary_key=True)
    length_mm = Column(Integer)  # longueur physique de la carte
    tdp = Column(Integer)
    price = Column(Float)
    __mapper_args__ = {"polymorphic_identity": "gpu"}


class Case(Product):
    __tablename__ = "cases"

    id = Column(Integer, ForeignKey("products.id"), primary_key=True)
    supported_formats = Column(String)  # ex: "ATX,mATX,ITX"
    max_gpu_length_mm = Column(Integer)
    price = Column(Float)
    __mapper_args__ = {"polymorphic_identity": "case"}


class Psu(Product):
    __tablename__ = "psus"

    id = Column(Integer, ForeignKey("products.id"), primary_key=True)
    wattage = Column(Integer, nullable=False)
    price = Column(Float)
    __mapper_args__ = {"polymorphic_identity": "psu"}
