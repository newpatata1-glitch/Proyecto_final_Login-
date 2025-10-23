def caja_intereses(dinero, porcentaje):
    return dinero + dinero * porcentaje

dinero = 100
dinero = caja_intereses(dinero, 0.04)  # 4%
print('Dinero con 4%:', dinero)

dinero = caja_intereses(dinero, 0.02)  # 2%
print('Dinero con 2%:', dinero)
