# turismo-cultural-riviera

Datos, scripts y figuras de la pieza **"El puente con Europa ya está tendido"** de Riviera Maya Economic Pulse: turismo cultural europeo en la Riviera Maya y la Península de Yucatán.

Método abierto y reproducible. Firma: **Riviera Maya Economic Pulse**.

## Qué contiene

- `scripts/G1_conectividad.py`: genera el gráfico firma (barras de conectividad europea) en tres tamaños más el OG.
- `data/conectividad_europea.csv`: datos agregados del gráfico (Cancún, Lima, Guatemala).
- `output/`: figuras (`G1_conectividad_800.png`, `_1600.png`, `.svg`, `pulse-og-europa.jpg`).
- `DESCARGAR.md`: de dónde bajar los datos crudos de fuente (no se redistribuyen, están en `.gitignore`).

## Los universos de datos (y por qué no se mezclan)

La pieza cruza fuentes que miden cosas distintas con instrumentos distintos. La regla del proyecto es que fuentes de distinta unidad no se restan ni se comparan de forma directa; se declara la incomparabilidad.

- **Conectividad aérea (SEDETUR con datos de ASUR y SEDENA).** Cuenta ciudades europeas conectadas con el Caribe Mexicano (corredor ASUR/SEDENA, Cancún dominante), dic-2025. Los conteos de Lima y Guatemala son por aeropuerto y de fuente secundaria: la brecha se sostiene en su dirección, no en el conteo exacto.
- **Perfil del viajero (PROMPERU, Perfil del Turista Extranjero 2019).** Mide personas por encuesta de intercepción: estancia, gasto, motivación y nacionalidad. Es Perú 2019, describe al segmento, no a la Riviera.
- **Afluencia a sitios (INAH; DDC Cusco).** Miden boletos o visitas, no personas ni turistas encuestados. No son la misma unidad que PROMPERU, no se restan entre sí. Chichén y Machu Picchu se comparan como afluencia de boletos, con la salvedad del tope diario de acceso de Machu Picchu.
- **Transporte terrestre (SICT, Estadística Básica del Autotransporte Federal 2025).** Cuenta vehículos por clase, no capacidad en asientos.
- **Medición del segmento (EVI de INEGI; Datatur de SECTUR).** La EVI da Europa como bloque, sin país, sin actividad, sin corte subnacional; Datatur desglosa país por país pero no cruza aeropuerto con país. El tamaño del segmento hoy se triangula, no se mide.

## Guardrails (no negociables)

- El conteo de conectividad de Cancún (15) es regional ASUR/SEDENA; los de Lima (4) y Guatemala (1) son por aeropuerto y de fuente secundaria. Unidades no idénticas, declarado en el pie de figura.
- La frecuencia semanal exacta de los charters polacos es un hueco parcial: la rotación semanal es una inferencia (cp), no un dato de frecuencia publicado.
- La "bolsa" de 250,000 a 290,000 europeos es un cálculo propio con incertidumbre alta y supuestos explícitos (ver nota metodológica de la pieza). Es un techo teórico del lado peruano, no una proyección para México.
- El gasto de 1,689 dólares es del viaje completo a Perú, no atribuible a una excursión a Chichén.
- Las cifras del cierre de Chichén (9,000/día, 4 MDP/día) son estimaciones de prensa, etiquetadas como tales.
- No se mide capacidad de transporte de grupo ni un "déficit": es hueco declarado.
- El estatus de la estación de Chichén del Tren Maya no está confirmado; se menciona sin dato duro.

## Reproducir

Requiere Python con matplotlib.

```
python scripts/G1_conectividad.py
```

Escribe las cuatro figuras en `output/`. Los datos de entrada están en `data/conectividad_europea.csv` (aquí embebidos en el script por ser tres filas).

## Checksums (SHA-256)

```
6a4987fd2319e2a2c631796a4fa698e4f6459c93aaf9a567cbba5e29c61201a4  output/G1_conectividad_1600.png
8e176c592a692736be962467cebd49b8eca4490b26669c0bd242d4cdd7f76b9f  output/G1_conectividad_800.png
9a39b2a189faed66eb4806110ab1a494c52622789ea148eda484cad421bc87e5  output/G1_conectividad.svg
f00b44b6c35d2cded2d324d826dfa9d4d22669f67d41926cd738afb894616fba  output/pulse-og-europa.jpg
ab4da10d60ec0d99a858ac48791c74facdc8d4bc68d32b854d4a9c0977092c5e  data/conectividad_europea.csv
```

## Licencia

Código MIT, datos y figuras CC BY 4.0. Atribución: "Riviera Maya Economic Pulse". Ver `LICENSE`.
