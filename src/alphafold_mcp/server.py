"""AlphaFold DB MCP server over stdio."""
from urllib.parse import quote

import httpx2
from mcp.server import MCPServer

mcp = MCPServer("AlphaFold", version="0.2.0")
BASE_URL = "https://alphafold.ebi.ac.uk/api"


async def request_api(method: str, path: str, *, path_params: dict,
                      query: dict, body: list | None = None) -> dict | list | str:
    encoded = {key: quote(str(value), safe="") for key, value in path_params.items()}
    url = BASE_URL + path.format(**encoded)
    params = {key: value for key, value in query.items() if value is not None}
    async with httpx2.AsyncClient(timeout=30.0, follow_redirects=False) as client:
        response = await client.request(method, url, params=params, json=body)
    if response.is_error or response.is_redirect:
        raise RuntimeError(f"AlphaFold API returned HTTP {response.status_code}")
    try:
        return response.json()
    except ValueError:
        return response.text


def main() -> None:
    from . import tools  # noqa: F401 - register generated tools
    mcp.run(transport="stdio")
