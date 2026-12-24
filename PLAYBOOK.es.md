# Crea tu propio panel de evidencias

Con Dato o suposición, vas a crear una página que funciona sin conexión, con cifras que puedes revisar cuando cambie la fuente. El mismo proceso sirve para otros temas que cuenten con datos públicos.

```text
Fuentes originales → dados.json → generador Python → panel HTML
                         ↓                             ↓
                     validación               hoja de verificación
```

## Antes de empezar

Necesitas Python 3.10 o posterior, Git, un navegador y una carpeta vacía. El código usa la biblioteca estándar de Python. El panel es gratuito y los archivos se pueden usar sin conexión. Para consultar las fuentes, necesitas internet. Revisa los pasos y las pruebas en la copia original antes de cambiar los datos.

## Estructura final

```text
kit/
  dados.json     Indicadores, fechas, fuentes y límites.
  gerar.py       Valida los datos y genera las tarjetas.
  modelo.html    Estructura y estilos, con un filtro integrado.
  index.html     Panel generado que se puede abrir directamente.
  folha.html     Hoja de verificación lista para completar e imprimir.
testes/
  test_kit.py    Comprueba los datos y la página generada.
```

## 1. Empieza por los datos

Desde la carpeta vacía, crea la estructura y copia la serie oficial de ejemplo. Los archivos de implementación en `referencia/` sirven para comparar lo que escribiste en cada paso.

```bash
git clone https://github.com/inematds/ia-e-a-economia referencia
mkdir -p meu-painel/kit meu-painel/testes
cp referencia/kit/dados.json meu-painel/kit/
cd meu-painel
python3 -m json.tool kit/dados.json > /dev/null
```

El último comando debe terminar con el código 0. En `dados.json`, cada elemento tiene una clave estable, un tema, una medida y campos que ayudan a interpretar el valor. Si cambias la medida, registra el período y la fuente en el mismo elemento.

## 2. Define los indicadores

Abre `kit/dados.json` en el editor. Guarda el valor con su unidad, el período y el tipo de evidencia. En `recorte`, explica dónde y en qué población se obtuvo la cifra. En `limite`, escribe una conclusión que parezca plausible, pero que la cifra por sí sola no permita sostener. Usa la dirección HTTPS de la página o del documento original.

Si quieres ayuda de un agente, pega este mensaje en una conversación:

> Lee mi archivo kit/dados.json y abre cada documento citado. Verifica la cifra, el período, la unidad, el universo y el método publicado. Devuélveme una tabla de discrepancias con las páginas o secciones que consultaste. Distingue las estimaciones de las mediciones. Pídeme confirmación antes de editar.

El ejemplo usa cuatro temas. Para cambiar de tema, ajusta los temas en `kit/gerar.py` y los botones en `kit/modelo.html`. Actualiza las pruebas para que reflejen el nuevo conjunto y sigue comprobando cada valor. Mantén claros los límites y usa la misma definición en cada comparación.

## 3. Valida la fuente antes de generar el panel

Crea `kit/gerar.py`. Lee la lista con `json.loads` y comprueba que cada ficha incluya un valor, una fecha, una fuente, una descripción del grupo y un límite. En un conjunto que use los mismos filtros que el original, acepta únicamente Exposição, Adoção, Produtividade y Renda. Usa `urlsplit` para rechazar las direcciones que no usen HTTPS. Usa un conjunto de identificadores para detectar duplicados. Implementa una comprobación en cada paso y compara tu código con la función `validar` en `../referencia/kit/gerar.py`.

Para comprobar este paso, llama a la función de validación con los datos iniciales e imprime el total. `python3 kit/gerar.py` debe contar seis fichas. Cambia temporalmente la URL de una de ellas por `sem-fonte`. La validación debe indicar cuál es la ficha inválida. Restaura el enlace original.

## 4. Conecta los datos con la página y prueba el filtro

Crea `kit/modelo.html`. Agrega un contenedor para las tarjetas y coloca dentro la marca `<!-- indicadores -->`. Para cada ficha, crea un elemento `article` con `data-tema`, título, valor, alcance, límite y enlace a la fuente. Escapa los textos con `html.escape` antes de insertarlos. Usa la función `montar` de `../referencia/kit/gerar.py` como referencia. Al generar la página, reemplaza la marca por el conjunto de tarjetas y guarda `kit/index.html`.

Crea un botón para cada tema siguiendo el fragmento `nav#filtros` en `../referencia/kit/modelo.html`. Haz que el botón llame a la función que activa `hidden` en las tarjetas de otro tema. Actualiza `aria-pressed` y el texto que indica cuántas tarjetas están visibles. Abre `kit/index.html`. En la copia inicial, Todos muestra seis tarjetas y Adoção muestra dos.

## 5. Crea la hoja y vuelve a ejecutar las pruebas

En `kit/folha.html`, agrega cinco campos para la afirmación, la fuente, el alcance, la clasificación y la conclusión. Asocia cada etiqueta con su campo mediante `for` y agrega un botón que llame a `window.print()`. Comprueba un caso antes de continuar. Completa los campos y abre la vista previa de impresión. Usa el archivo `../referencia/kit/folha.html` para comparar los ejemplos.

Adapta `../referencia/testes/test_kit.py` a tu implementación. Comprueba la generación con datos válidos, el manejo de un registro sin fuente o sin límite, la detección de identificadores duplicados y el escape de los valores. Si reprodujiste el generador de referencia, este comando copia el conjunto de pruebas compatible:

```bash
cp ../referencia/testes/test_kit.py testes/
python3 kit/gerar.py
python3 -m unittest discover -s testes
```

Con la copia inicial, el generador indica en portugués que hay seis fichas y el conjunto de pruebas termina con siete pruebas y `OK`.

## Rutina de actualización

Usa la fecha de publicación de las series para decidir cuándo volver a consultar la fuente. No necesitas un temporizador. La próxima vez, compara el período y la metodología, actualiza las cifras y repite los pasos 3 a 5. La salida de las pruebas es el registro mínimo de cada actualización.

## Si falla una prueba

Si el panel no se puede reproducir, genéralo de nuevo y revisa las diferencias en el HTML. Si la validación indica que una fuente es inválida, abre la publicación oficial y corrige la dirección. Si la prueba de un valor falla después de una actualización intencional, verifica la fuente y ajusta la prueba para que espere el nuevo valor. Si cambió el alcance de la medición, registra la pérdida de comparabilidad.

## Adáptalo a otro tema

Reemplaza los indicadores por un conjunto con el que trabajes. Conserva la hoja. El último campo te obliga a reformular la afirmación de acuerdo con la evidencia que encontraste.
