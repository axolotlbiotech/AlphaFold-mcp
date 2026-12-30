# AlphaFold MCP

Conecta tu asistente de IA con la base de datos de AlphaFold para consultar estructuras de proteínas y sus datos asociados desde el chat.

## ¿Qué puedes hacer?

- Buscar predicciones de una proteína con su identificador UniProt.
- Consultar información sobre complejos y anotaciones.
- Consultar datos de quinasas y sitios de fosforilación.

Necesitas un cliente compatible con MCP, como Codex, Claude o Cursor, y conexión a Internet.

## Instalar

1. Instala [uv](https://docs.astral.sh/uv/getting-started/installation/) si aún no lo tienes.
2. Abre una terminal y ejecuta

   ```bash
   uvx add-mcp axolotlbiotech/AlphaFold-mcp
   ```

3. Selecciona tu cliente cuando el instalador te lo pida.
4. Reinicia el cliente o recarga sus servidores MCP si es necesario.

## Probar en el chat

Escribe, por ejemplo

> Consulta en AlphaFold la estructura de la proteína con identificador UniProt P69905 y dime dónde puedo ver el modelo.

También puedes pedir un resumen de las anotaciones de una proteína. Si no sabes su identificador, búscalo primero en [UniProt](https://www.uniprot.org/).

## Configuración manual

Si tu cliente permite añadir servidores MCP manualmente, usa estos datos.

- **Comando** `uvx`
- **Argumentos** `--from`, `git+https://github.com/axolotlbiotech/AlphaFold-mcp.git`, `AlphaFold-mcp`

Si el paquete ya está disponible en PyPI, también puedes usar `uvx` con el único argumento `alphafold-mcp`.

## Si algo no funciona

- Si la terminal no reconoce `uvx`, instala uv y abre una terminal nueva.
- Si el servidor no aparece, recarga tu cliente y comprueba que MCP esté habilitado.
- Si no hay resultados, revisa el identificador UniProt y tu conexión a Internet.

## Créditos y uso de datos

Los datos proceden de [AlphaFold DB](https://alphafold.ebi.ac.uk/), de EMBL-EBI y Google DeepMind. Los datos generales se ofrecen bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Los datos de AlphaFold Kinome están sujetos a [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/), que restringe su uso comercial.
