## qr-decomp

Este desafío utiliza la [Descomposición QR de una matriz](https://en.wikipedia.org/wiki/QR_decomposition) para dividir una matriz de 4x4 en dos matrices ($Q$ y $R$). Los 16 caracteres de la flag se codifican por filas (en ASCII) en la matriz $M$ antes de la descomposición.

El código QR 1 solo explica la idea (`M -> Q * R`).

Al ensamblar las dos mitades 2a (esquinas) y 2b (cruz central) se obtiene un QR con la matriz ortogonal $Q$:

    Q =
    [-0.36408  0.91687 -0.12204  0.10905]
    [-0.65856 -0.12950  0.51801 -0.53027]
    [-0.58361 -0.34020 -0.73140  0.09339]
    [-0.30519 -0.16382  0.42641  0.83558]

Al ensamblar las mitades 3a (triángulo inferior) y 3b (triángulo superior) se obtiene la matriz triangular superior $R$:

    R =
    [-186.77 -176.07 -152.44 -155.45]
    [      0  22.791  30.126  10.961]
    [      0       0  33.796  56.303]
    [      0       0       0  66.235]

Multiplica $Q \times R$, redondea al entero más cercano y convierte los 16 valores ASCII a texto. Con Python:

    import numpy as np
    M = np.rint(Q @ R).astype(int)
    print("".join(map(chr, M.flatten())))

Resultado: `DUOC{qr_m_64928}`
