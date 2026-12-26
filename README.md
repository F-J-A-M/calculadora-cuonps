# Calculadora de síntesis de CuONPs

Herramienta web para planificar síntesis de nanopartículas de óxido de cobre por
precipitación con hidróxido sódico. Se indican el precursor, la concentración y
el volumen, y devuelve todo lo que hay que pesar, medir y anotar.

Forma parte de [Handlens](https://f-j-a-m.github.io/es/), una colección gratuita de herramientas web para investigar.

## Qué hace

- **Disoluciones madre**: masa a pesar y volumen de enrase para la sal de cobre y
  para el NaOH, con el total que necesita la tanda y un margen configurable.
  Avisa si el aforado elegido no llega.
- **Por síntesis**: milimoles de cobre, volumen de base, CuO teórico y pH final
  esperado. Se pueden planificar varias síntesis a la vez en una tabla.
- **Adición de la base**: reparto en fracciones con su cronograma, el volumen de
  cada una y el intervalo entre ellas. Avisa si una fracción se sale del rango
  útil de la micropipeta.
- **Lavado**: número de tubos de centrífuga, volumen por tubo y conversión de rpm
  a fuerza centrífuga relativa (× g), que es lo que piden las revistas. Avisa si
  sale un número impar de tubos.
- **Después de la síntesis**: rendimiento frente al CuO teórico, pérdida de masa
  en mufla con el Cu(OH)₂ residual estimado, y volumen de ácido para acidificar
  el sobrenadante que se guarda para medir el cobre no precipitado.
- **Hoja de lote** en texto plano, con las casillas que se rellenan a mano
  durante la síntesis, lista para copiar al cuaderno.

Admite síntesis con extracto vegetal: hay campos para el volumen de extracto y
para la base que consume (en mmol de OH⁻ por mL), de modo que el pH estimado
tenga en cuenta ese consumo. Ese dato sale de la curva de valoración del extracto
con NaOH; mientras no se introduzca, la página avisa de que el pH estimado saldrá
más alto que el real.

## Cómo se usa

Abre `index.html`. Funciona de dos maneras:

- **Publicado en la web**, a través de GitHub Pages.
- **En local**, descargando `index.html` y abriéndolo con doble clic. No necesita
  conexión ni instalar nada.

La página se abre con una tanda de ejemplo de tres síntesis cargada.

## Privacidad de los datos

Lo que se introduce **no sale del navegador**. No se envía a ningún servidor. Se
guarda en el almacenamiento local para no tener que repetirlo entre sesiones, y
se puede borrar vaciando los datos del sitio.

## Fórmulas

- **Cobre**: `n(Cu) = C(sal) × V(sal)`.
- **Base**: `n(OH⁻) = relación × n(Cu)`, y `V(NaOH) = n(OH⁻) / C(NaOH)`.
- **CuO teórico**: `n(Cu) × 79,55 g/mol`, suponiendo que todo el cobre precipita
  y se convierte en óxido.
- **pH final esperado**: la precipitación consume 2 OH⁻ por cada Cu²⁺, de modo
  que `[OH⁻] = (n(OH⁻) − 2·n(Cu) − base consumida por el extracto) / V final` y
  `pH = 14 + log₁₀[OH⁻]` a 25 °C. Es una estimación termodinámica de partida que
  ignora la fuerza iónica y el complejado del cobre: orienta, no sustituye a la
  medida.
- **Fuerza centrífuga**: `RCF = 1,118 × 10⁻⁵ × r(cm) × rpm²`.
- **Rendimiento**: `masa seca / CuO teórico × 100`.
- **Mufla**: `pérdida (%) = (m₁ − m₂) / (m₁ − m₀) × 100`. El paso de Cu(OH)₂ a
  CuO pierde un 18,5 % de masa, así que el Cu(OH)₂ residual aproximado es
  `pérdida / 18,5 × 100`.

### Verificación

La aritmética está contrastada contra los valores calculados a mano en el
protocolo de referencia del laboratorio: milimoles de cobre y de base, volumen de
NaOH, CuO teórico, reparto en fracciones, exceso de OH⁻ y pH esperado, masas de
las disoluciones madre, número de tubos de centrífuga y fuerza centrífuga.

## Estructura

La herramienta es un único archivo, `index.html`, con el HTML, los estilos y el código dentro. No
hay dependencias, ni instalación, ni paso de compilación: editar ese archivo y
guardarlo es todo lo que hace falta para cambiar la herramienta.

## Seguridad en el laboratorio

La página recoge los avisos del protocolo (NaOH corrosivo y exotérmico al
disolverse, nitrato de cobre comburente y tóxico para los organismos acuáticos,
disoluciones a 98 °C, polvo seco que no debe inhalarse, residuos al bidón de
metales pesados). No sustituyen a las fichas de seguridad de los proveedores ni
al procedimiento de residuos de cada laboratorio.

## Versión en inglés

`en/index.html` es la misma herramienta en inglés, servida en
<https://f-j-a-m.github.io/calculadora-cuonps/en/>. No se escribe a mano: la **genera un
programa** a partir de la española, para que el código de cálculo sea
exactamente el mismo en los dos idiomas.

- `traduccion/ingles.txt` es la tabla de traducción: dice de qué archivo sale, a
  cuál va y, línea a línea, qué texto español (`-`) se cambia por qué texto
  inglés (`+`). Con `~` se marca lo que debe quedarse en español. Los textos
  `L('español','inglés')` ya van en los dos idiomas y no se tocan.
- `python3 traduccion/generar.py` rehace la página en inglés; `--revisar` solo
  comprueba que está al día y falla si no lo está.

**Después de tocar `index.html` hay que volver a generar la versión en inglés.**
Si un texto de la tabla ya no está en la página, el programa se para y dice
cuál: entonces hay que actualizar la tabla, nunca el archivo generado.

## Cómo citar

Álvarez-Martínez FJ, Díaz-Puertas R. Calculadora de síntesis de CuONPs [aplicación web]. 2026. <https://doi.org/10.5281/zenodo.25572530>

La página ofrece la cita en texto, BibTeX y RIS. Sale de los datos que hay al
final de `index.html`, donde está el DOI de Zenodo en `DOI`. Ese DOI vale para
todas las versiones; cada versión publicada tiene además el suyo. El depósito
lleva el título en los dos idiomas (CuONP Synthesis Calculator / Calculadora de síntesis de CuONPs), porque la
página inglesa cita la herramienta con su nombre en inglés.

`tarjeta.png` es la imagen que aparece al compartir el enlace; la de la página
inglesa está en `en/tarjeta.png`.

## Créditos

Los autores son Francisco Javier Álvarez-Martínez y Rocío Díaz-Puertas. La ha
programado Francisco Javier Álvarez-Martínez, que responde del contenido, con
ayuda de Claude, un modelo de inteligencia artificial de Anthropic.

## Licencia

[MIT](LICENSE).
