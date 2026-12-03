## Cómo resolverlo
* Este es un cifrado por sustitución monoalfabética estándar, donde las letras A-Z, el punto (`.`) y la coma (`,`) fueron reemplazados por runas.
* Nota: Las runas están inspiradas en las [runas Cirth](https://omniglot.com/conscripts/cirth.htm), pero utilizan un mapeo propio.
* Intencionalmente se conservaron los caracteres `{` y `}` sin cifrar.
* De este modo, los participantes pueden identificar las letras del prefijo de la flag de inmediato.
* Buscar palabras frecuentes en inglés (`A, I, an, and, the, in`) permite descifrar el resto del pergamino.
* La palabra clave descifrada en el pergamino es `viridian`, que corresponde a la flag configurada `DUOC{sustitucion_runas_esmeralda_81354}`.

## Runas adicionales para dígitos y guion bajo

El alfabeto original solo cubría A–Z, punto, coma y espacio; las llaves se dejaron con un glifo propio. Como la flag institucional lleva dígitos y guiones bajos, se dibujaron 11 runas nuevas con el mismo estilo de trazo (`challenge/make_extra_runes.py`, que escribe en `challenge/png_letters/`):

| Símbolo | Runa | Símbolo | Runa |
|---|---|---|---|
| `0` | rombo | `5` | pentágono |
| `1` | óvalo | `6` | zigzag diagonal |
| `2` | triángulo | `7` | dos diagonales paralelas |
| `3` | tres barras horizontales | `8` | dos barras verticales |
| `4` | cuadrado | `9` | rombo sobre un tallo |
| `_` | barra horizontal con tallo hacia arriba | | |

Para resolver el reto, quien participe debe deducir esas runas por contexto: la flag empieza con `DUOC{` (las cinco runas de ese prefijo se identifican de inmediato), las palabras vienen separadas por `_` y el bloque final son cinco dígitos.

`distfiles/Dragon-Spell.png` es el pergamino original con la última línea reemplazada. `challenge/letters.py` ya reconoce dígitos y `_`. Los archivos intermedios `challenge/output_vertical.png` y `challenge/output_vertical_resize.png` no se regeneraron.
