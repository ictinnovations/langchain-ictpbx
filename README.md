# langchain-ictpbx

**Developed by [ICT Innovations](https://ictinnovations.com/?utm_source=github&utm_medium=referral&utm_campaign=oss&utm_content=langchain-ictpbx)** · [All our open source projects](https://ictinnovations.com/projects/?utm_source=github&utm_medium=referral&utm_campaign=oss&utm_content=langchain-ictpbx)

LangChain tools for querying an [ICTPBX](https://ictpbx.com) server — the multi-tenant,
white-label IP-PBX built on the ICTCore framework. Let an agent read your PBX state:
extensions, DID numbers, SIP trunks, tenants and live PBX statistics.

## Install

```bash
pip install langchain-ictpbx
```

## Tools

`list_extensions`, `list_dids`, `list_providers`, `get_pbx_statistics`, `list_tenants` — bundled by `ICTPBXToolkit`.

## Usage

```python
from langchain_ictpbx import ICTPBXToolkit

toolkit = ICTPBXToolkit.from_credentials(
    base_url="https://your-ictpbx/api", username="admin@example.com", password="...",
)
tools = toolkit.get_tools()
# pass `tools` to any LangChain agent
```

The tools are a client for an ICTPBX / ICTCore server, so they need a reachable install and an
API account (login is by email). They read PBX state; they do not place calls.

---

Built and maintained by [ICT Innovations](https://www.ictinnovations.com/) — the team behind ICTPBX, [ICTFax](https://ictfax.org), ICTDialer and ICTContact.
