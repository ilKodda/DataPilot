# ¿Cuánto pesa un lote típico?

Una planta tiene tres líneas de producción y registra el peso de una muestra por lote. Al juntar los registros, algunas filas se copiaron dos veces y faltan varias mediciones. ¿Qué media y mediana obtienes si usas una sola medición válida por lote?

[Descarga lotes.csv](./lotes.csv) y guarda una copia sin modificar junto a [verificar.py](./verificar.py). Los datos son ficticios. No necesitas enviar información personal ni datos de clase.

## Prueba de limpieza en DataPilot

1. Abre DataPilot y activa **Try the 100-lot example**. Cada código de `lote` identifica una muestra y `linea` indica dónde se produjo.
2. Elige **Drop rows with missing values**. En este CSV solo falta el peso de algunas muestras. Conserva los ceros en `defectos` porque indican que no se encontraron defectos.
3. Activa **Remove duplicate rows**. La app elimina las filas idénticas conservando una copia. Dos lotes distintos pueden tener el mismo peso.
4. Revisa la media, la mediana y la desviación estándar muestral. En **Interactive visualization**, elige **box**, X = **linea** e Y = **peso_g** para comparar las líneas de producción.
5. Pulsa **Download cleaned data as CSV** y guarda `limpio.csv` en esta carpeta.

## Comprueba el resultado

Desde esta carpeta, ejecuta el siguiente comando con Python 3.10 o posterior. En Windows también puedes usar `py` en lugar de `python`. El verificador solo usa la biblioteca estándar.

```bash
python verificar.py limpio.csv
```

El orden de las filas y columnas puede cambiar. El verificador compara cada registro, detecta repeticiones y muestra ejemplos de los lotes que debes revisar. Si ejecutas `python verificar.py` sin argumentos, solo calcula la referencia a partir del archivo original.

<details>
<summary>Ver solución y puntos de control</summary>

| Paso | Filas |
| --- | ---: |
| Archivo original | 103 |
| Después de excluir L012, L047, L068 y L095 por falta de peso | 99 |
| Después de quitar las copias de L005, L039 y L080 | 96 |

| Medida de peso | Resultado |
| --- | ---: |
| Media | 499.101 g |
| Mediana | 499.250 g |
| Desviación estándar muestral | 3.688 g |

En el cálculo de la varianza muestral, el divisor es 95. Si te quedan 77 filas, revisa si borraste los 19 lotes válidos con cero defectos.

Como ejercicio adicional, compara el peso medio por línea. La línea B tiene la media más baja con 496.950 g. Tres de los cuatro pesos ausentes corresponden a esa línea. ¿Cómo podría afectar eso a la comparación?

</details>

## Si encuentras un problema

[Abre un reporte en GitHub](https://github.com/ilKodda/DataPilot/issues/new) e indica la versión de DataPilot, los pasos que seguiste, qué esperabas y qué ocurrió. Usa el archivo ficticio para reproducir el fallo. Si no encuentras una opción, menciona en qué paso te quedaste.
