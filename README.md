# AlphaFold MCP

Servidor MCP en Python para consultar los datos archivados de AlphaFold Protein Structure Database. Las herramientas se generan a partir de `src/alphafold_mcp/openapi_alphafold.json`. El servidor utiliza el transporte stdio y la API pública `https://alphafold.ebi.ac.uk/api`.

## Instalación

Con uv y Python 3.11 o posterior, registra el servidor en tu cliente compatible mediante

```bash
uvx add-mcp axolotlbiotech/AlphaFold-mcp
```

Selecciona el cliente cuando se solicite. Para ejecutar el servidor directamente desde PyPI, una vez publicado

```bash
uvx alphafold-mcp
```

También puedes configurar un cliente MCP manualmente con el comando `uvx` y los argumentos `["alphafold-mcp"]`. Desde GitHub, el equivalente es `uvx --from git+https://github.com/axolotlbiotech/AlphaFold-mcp.git AlphaFold-mcp`.

## Herramientas

Las diez operaciones del documento incluyen consultas de predicciones, complejos, resúmenes, anotaciones y datos de quinasas y fosforilación. Los parámetros se validan con los esquemas generados. Se requiere conexión a Internet para consultar la API.

## Desarrollo

```bash
uv sync
uv run pytest -q
uv run python scripts/generate.py
uv build
```

Tras modificar el OpenAPI, actualiza las herramientas generadas y ejecuta las pruebas.

## Publicación

El flujo de GitHub Actions ejecuta las pruebas en cada cambio a main y en las solicitudes de incorporación. Una release publicada con etiqueta `v0.1.0` debe coincidir con la versión de `pyproject.toml`. También se puede iniciar el flujo manualmente para publicar la versión actual.

Configura en PyPI un editor de confianza para el repositorio `axolotlbiotech/AlphaFold-mcp`, el flujo `workflow.yml` y el entorno `pypi`. El flujo usa publicación de confianza de PyPI.

## Datos y atribución

Según el OpenAPI suministrado, los datos de AlphaFold están bajo CC BY 4.0, salvo los datos de AlphaFold Kinome, sujetos a CC BY-NC 4.0. Consulta las condiciones aplicables antes de utilizar los datos. AlphaFold DB es un recurso de EMBL-EBI y Google DeepMind.
