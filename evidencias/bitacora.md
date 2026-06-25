# Bitácora de errores y ajustes

| Nº | Archivo             | Error encontrado     | Mensaje o pista del error                  | Causa identificada                          | Ajuste aplicado                                      | Resultado                                |
|---:|---------------------|----------------------|--------------------------------------------|---------------------------------------------|------------------------------------------------------|------------------------------------------|
| 1  | src/main.py         | Variable mal escrita | NameError: name 'DATAFILE' is not defined  | Se usó `DATAFILE` en vez de `DATA_FILE`     | Cambié la línea a `pd.read_csv(DATA_FILE)`           | El programa cargó el CSV sin error        |
| 2  | src/main.py         | Columna inexistente  | KeyError: 'cantidad_total'                 | La columna real es `cantidad`               | Reemplacé `"cantidad_total"` por `"cantidad"`        | Se calcularon los totales correctamente   |
| 3  | src/generar_visual.py | Columna inexistente  | KeyError: 'cantidades'                     | El CSV tiene la columna `cantidad`          | Cambié `"cantidades"` por `"cantidad"`               | El gráfico se generó sin error            |
| 4  | src/generar_visual.py | Variable mal escrita | NameError: name 'GRAPH_PATH' is not defined | La variable correcta es `GRAPH_FILE`        | Cambié `plt.savefig(GRAPH_PATH)` por `plt.savefig(GRAPH_FILE)` | El gráfico se guardó en la carpeta resultados |

---

## Reflexión técnica

**¿Qué aprendiste al corregir los errores?**  
Aprendí que los mensajes de error son pistas útiles y que revisar las columnas reales del CSV evita confusiones.  

**¿Qué comando te ayudó más a validar el proyecto?**  
El comando `python src/validar_artefacto.py` porque confirma que todo está funcionando bien al final.  

**¿Qué mejorarías si tuvieras más tiempo?**  
Mejoraría la presentación del reporte y el estilo del gráfico para que sean más claros y atractivos para la comunidad.  
