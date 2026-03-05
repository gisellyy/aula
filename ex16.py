sintoma1 = input("o paciente esta com coriza?(sim/não): ")
sintoma2 = input("o paciente está com calafrios?(sim/não)")


if sintoma1 == "sim" and sintoma2 == "sim":
    print("possivel diagnostico: gripe ")
elif sintoma1 == "sim" and sintoma2 == "não":
    print("possivel diagnostico: resfriado comum")
else:
    print("sintomas não especificos, consulte um medico")