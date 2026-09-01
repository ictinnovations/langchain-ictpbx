from langchain_core.tools import BaseTool
from langchain_ictpbx import ICTPBXToolkit


def test_toolkit_builds_offline():
    tk = ICTPBXToolkit.from_credentials(base_url="http://x/api", username="u@x", password="p")
    tools = tk.get_tools()
    assert len(tools) == 5
    assert all(isinstance(t, BaseTool) for t in tools)
    assert {t.name for t in tools} == {
        "list_extensions", "list_dids", "list_providers", "get_pbx_statistics", "list_tenants",
    }
