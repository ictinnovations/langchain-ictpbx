"""LangChain tools for querying an ICTPBX / ICTCore server."""

from __future__ import annotations

import json
from typing import Optional

from langchain_core.callbacks import CallbackManagerForToolRun
from langchain_core.tools import BaseTool
from pydantic import ConfigDict

from langchain_ictpbx.client import ICTPBXClient


class _WithClient(BaseTool):
    model_config = ConfigDict(arbitrary_types_allowed=True)
    client: ICTPBXClient


def _fmt(items, fields):
    """Render a list of dicts as compact lines using the given fields."""
    if isinstance(items, dict):
        items = items.get("data", items.get("rows", [items]))
    if not items:
        return "No records found."
    lines = []
    for it in items:
        parts = []
        for f in fields:
            if it.get(f) is not None and it.get(f) != "":
                parts.append(f"{f}={it.get(f)}")
        lines.append(", ".join(parts))
    return "\n".join(lines)


class ListExtensionsTool(_WithClient):
    name: str = "list_extensions"
    description: str = "List the SIP extensions on the ICTPBX server (username, name, tenant)."

    def _run(self, run_manager: Optional[CallbackManagerForToolRun] = None) -> str:
        return _fmt(self.client.extensions(),
                    ["account_id", "username", "first_name", "last_name", "tenant_id", "type"])


class ListDidsTool(_WithClient):
    name: str = "list_dids"
    description: str = "List the DID phone numbers on the ICTPBX server and which tenant each belongs to."

    def _run(self, run_manager: Optional[CallbackManagerForToolRun] = None) -> str:
        return _fmt(self.client.dids(), ["id", "phone", "tenant_id", "active"])


class ListProvidersTool(_WithClient):
    name: str = "list_providers"
    description: str = "List the SIP providers / trunks configured on the ICTPBX server."

    def _run(self, run_manager: Optional[CallbackManagerForToolRun] = None) -> str:
        return _fmt(self.client.providers(), ["provider_id", "name", "host", "service_flag", "tenant_id"])


class GetPbxStatisticsTool(_WithClient):
    name: str = "get_pbx_statistics"
    description: str = (
        "Get a snapshot of ICTPBX counts: extensions, devices, ring groups, "
        "call queues, IVR menus, voicemails and conferences."
    )

    def _run(self, run_manager: Optional[CallbackManagerForToolRun] = None) -> str:
        stats = self.client.pbx_statistics()
        if isinstance(stats, dict):
            return "\n".join(f"{k}: {v}" for k, v in stats.items())
        return json.dumps(stats)[:800]


class ListTenantsTool(_WithClient):
    name: str = "list_tenants"
    description: str = "List the tenants on the ICTPBX server (super-admin only). Multi-tenant white-label view."

    def _run(self, run_manager: Optional[CallbackManagerForToolRun] = None) -> str:
        return _fmt(self.client.tenants(), ["tenant_id", "company", "first_name", "last_name", "email"])
