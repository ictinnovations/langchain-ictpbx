"""ICTPBX toolkit: bundles the query tools around one client."""

from __future__ import annotations

from typing import List

from langchain_core.tools import BaseTool, BaseToolkit
from pydantic import ConfigDict

from langchain_ictpbx.client import ICTPBXClient
from langchain_ictpbx.tools import (
    GetPbxStatisticsTool,
    ListDidsTool,
    ListExtensionsTool,
    ListProvidersTool,
    ListTenantsTool,
)


class ICTPBXToolkit(BaseToolkit):
    """Toolkit of ICTPBX query tools sharing one authenticated client.

    Example:
        toolkit = ICTPBXToolkit.from_credentials(
            base_url="https://demo.ictpbx.com/api", username="admin@ictcore.org", password="...",
        )
        tools = toolkit.get_tools()
    """

    model_config = ConfigDict(arbitrary_types_allowed=True)
    client: ICTPBXClient

    @classmethod
    def from_credentials(cls, base_url: str, username: str, password: str,
                         verify_tls: bool = True) -> "ICTPBXToolkit":
        return cls(client=ICTPBXClient(
            base_url=base_url, username=username, password=password, verify_tls=verify_tls,
        ))

    def get_tools(self) -> List[BaseTool]:
        return [
            ListExtensionsTool(client=self.client),
            ListDidsTool(client=self.client),
            ListProvidersTool(client=self.client),
            GetPbxStatisticsTool(client=self.client),
            ListTenantsTool(client=self.client),
        ]
