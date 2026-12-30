import json
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import AsyncMock, patch

from mcp import Client

from alphafold_mcp.server import mcp, request_api
from alphafold_mcp import tools

ROOT = Path(__file__).resolve().parents[1]


class ServerTests(unittest.IsolatedAsyncioTestCase):
    async def test_registered_tools_match_spec(self):
        spec = json.loads((ROOT / "src/alphafold_mcp/openapi_alphafold.json").read_text())
        registered = await mcp.list_tools()
        self.assertEqual(len(registered), sum(len(p) for p in spec["paths"].values()))
        self.assertIn("get_prediction", {tool.name for tool in registered})

    async def test_sdk_client_lists_tools(self):
        async with Client(mcp) as client:
            result = await client.list_tools()
            self.assertIn("get_prediction", {tool.name for tool in result.tools})

    async def test_tool_passes_path_and_query(self):
        with patch.object(tools, "request_api", new_callable=AsyncMock) as request:
            request.return_value = [{"entryId": "example"}]
            result = await tools.get_prediction("P12345", include_complexes=True)
            self.assertEqual(result, [{"entryId": "example"}])
            request.assert_awaited_once_with(
                "GET", "/prediction/{qualifier}",
                path_params={"qualifier": "P12345"},
                query={"sequence_checksum": None, "include_complexes": True},
            )

    async def test_http_request_encoding_and_body(self):
        response = unittest.mock.Mock(is_error=False, is_redirect=False)
        response.json.return_value = {"ok": True}
        client = AsyncMock()
        client.__aenter__.return_value = client
        client.request.return_value = response
        with patch("alphafold_mcp.server.httpx2.AsyncClient", return_value=client):
            result = await request_api("POST", "/example/{id}",
                path_params={"id": "a/b"}, query={"count": False, "unused": None},
                body=["P12345"])
        self.assertEqual(result, {"ok": True})
        client.request.assert_awaited_once_with(
            "POST", "https://alphafold.ebi.ac.uk/api/example/a%2Fb",
            params={"count": False}, json=["P12345"],
        )

    def test_generated_files_are_current(self):
        subprocess.run([sys.executable, "scripts/check_generated.py"], cwd=ROOT, check=True)
