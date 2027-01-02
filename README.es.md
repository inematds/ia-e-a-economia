# Dato o suposición · IA y la economía

[![Dato o suposición](guia/assets/banner-es.jpg)](https://inematds.github.io/ia-e-a-economia/guia/es/)

[Português](README.md) · [English](README.en.md) · [Español](README.es.md)

## Qué es

Lees que la IA va a cambiar el empleo, pero quieres saber de dónde salió esa información. Dato o suposición es un kit gratuito con indicadores sobre trabajo, uso de IA, productividad e ingresos. Para cada cifra, consulta la fuente, el período, a quiénes abarca y hasta dónde llega la evidencia. La hoja te ayuda a verificar una afirmación en pocos pasos. Solo tienes que abrirla en el navegador.

🎬 Video (en portugués): [¿La IA va a quitar empleos? Separa la tarea del puesto de trabajo antes de creerlo](https://www.youtube.com/watch?v=I-Ou-apPYCQ)

🎬 Short (en portugués): [Comprueba las cifras de la IA antes de creerlas](https://www.youtube.com/watch?v=rnZA9WZfNEw)

🎬 Short (en portugués): [¿15% más de qué? Lo que el estudio de IA midió de verdad](https://www.youtube.com/watch?v=uM8MEq5eIK4)

🎬 Short (en portugués): [¿1 de cada 4 perderá el empleo por la IA? Qué mide la cifra](https://www.youtube.com/watch?v=iWEzgGdGvuc)

[Abrir la guía](https://inematds.github.io/ia-e-a-economia/guia/es/) · [Usar el panel](https://inematds.github.io/ia-e-a-economia/kit/) · [Completar la hoja](https://inematds.github.io/ia-e-a-economia/kit/folha.html) · [Construir desde cero](PLAYBOOK.es.md)

## Pídele ayuda a tu IA

Copia la [instrucción](PEDIDO.es.md) si quieres ayuda para verificar una afirmación. También puedes completar la hoja por tu cuenta.

## Cuánto cuesta

Nada: la guía y el kit son gratuitos, y el panel y la hoja funcionan en el navegador sin IA y sin cobro por uso. Solo si quieres ayuda de tu IA para verificar una frase usas la cuenta que ya tienes en ella. Si es un plan de pago, revisa el precio en el sitio oficial.

- **🧠 IA:** Opcional. Con la solicitud lista del kit, te ayuda a encontrar la fuente, clasificar la frase y proponer una conclusión. Esto consume el límite de tu plan.
- **⚙️ Programa, sin IA:** El panel, los filtros y la hoja funcionan en el navegador, incluso sin conexión. El generador y las pruebas se ejecutan en Python en tu computadora. Nada de esto consume IA.

## Qué incluye el kit

Este kit te ayuda a verificar qué afirmaciones respaldan las cifras sobre IA y economía.

- **Panel local.** Filtra seis indicadores por tema y abre la fuente cuando la necesites.
- **Hoja Dato o suposición.** Registra una afirmación, clasifica la evidencia e imprime la ficha.
- **Datos actualizables.** Usa el JSON para corregir, actualizar o adaptar los indicadores.
- **Playbook.** Vuelve a crear el panel con un tema diferente.
- **Pruebas.** Comprueba la coherencia de los archivos, las fuentes registradas y la generación del panel.

## Instalación técnica

Abre `kit/index.html` y `kit/folha.html` en el navegador. Ambas páginas funcionan sin conexión. Para volver a generar el panel, usa Python 3.10 o posterior. Solo se necesita la biblioteca estándar.

```bash
git clone https://github.com/inematds/ia-e-a-economia
cd ia-e-a-economia
python3 kit/gerar.py
python3 -m unittest discover -s testes
```

Los datos están en `kit/dados.json`. El generador valida los campos e inserta las tarjetas en el HTML de `kit/modelo.html`. Los enlaces solo se abren cuando haces clic en ellos. La hoja se conserva en la memoria de la página hasta que sales de ella. Imprímela o guárdala como PDF si quieres conservarla.

## El proceso, de principio a fin

| Paso | Acción | Quién lo hace |
|---|---|---|
| 1 | Abre los enlaces de `kit/dados.json` y verifica la cifra, el período y la población que abarca | Tú |
| 2 | Edita el JSON con el dato actualizado y explica el alcance de la fuente | Tú |
| 3 | Ejecuta `python3 kit/gerar.py` | Script |
| 4 | Ejecuta `python3 -m unittest discover -s testes` | Script |
| 5 | Abre `kit/index.html` y `kit/folha.html`, prueba los filtros y completa un ejemplo | Tú |
| 6 | Usa `git commit` y `git push` para publicar en tu GitHub Pages, si quieres | Tú |

**Tres perspectivas.** La guía presenta el recorrido, el [Playbook](PLAYBOOK.es.md) explica cómo construir el panel y el kit funcional está en [kit/](kit/).

## Fuentes e interpretación de los datos

Para la OIT, la exposición es una estimación de cómo la IA generativa puede afectar a las tareas. En la OCDE y el IBGE, el uso de IA se refiere al conjunto de empresas que abarca cada encuesta. El estudio sobre atención al cliente mide la productividad en una implementación específica. La participación de los ingresos del trabajo se mide de forma agregada. Cada indicador incluye un enlace a la fuente original y su contexto.

Contenido abierto y gratuito de [INEMA.CLUB](https://inema.club). Código bajo licencia MIT.
