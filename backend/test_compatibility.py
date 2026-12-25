from models import Cpu, Motherboard, Ram, Gpu, Case, Psu
from compatibility import check_build, check_ram_motherboard

# Composants de test, créés en mémoire : rien n'est lu ni écrit dans la base.
cpu = Cpu(name="AMD Ryzen 5 7600", socket="AM5", tdp=65)
motherboard = Motherboard(name="MSI B650M", socket="AM5", ram_type="DDR5", format="mATX")
motherboard_intel = Motherboard(name="MSI B760M", socket="LGA1700", ram_type="DDR4", format="mATX")
motherboard_dual = Motherboard(name="Asrock H610M_combo_II", socket="LGA1700", ram_type="DDR4,DDR5", format="mATX")
ram = Ram(name="Corsair Vengeance 32GB", type="DDR5")
gpu = Gpu(name="RTX 4060", length_mm=200, tdp=115)
case = Case(name="Fractal Design Node 304", supported_formats="mATX,ITX", max_gpu_length_mm=310)
psu = Psu(name="EVGA 600 BR", wattage=600)


def test_build():
    assert check_build(cpu,motherboard,ram,gpu,case,psu)["compatible"] == True

def test_build_intel():
    assert check_build(cpu,motherboard_intel,ram,gpu,case,psu)["compatible"] == False

def test_build_ram_ddr4_ddr5():
    assert check_ram_motherboard(ram,motherboard_dual)[0] == True
