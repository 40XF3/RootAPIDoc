# Root API Reference

Developer documentation for the Root backend API (the gRPC-Web API used by
`web.rootapp.com`).

- **[ROOT_API.md](ROOT_API.md)** — conventions, authentication, identifiers, error
  model, and detailed per-endpoint docs with request/response layouts and examples.
- **[ENDPOINTS.md](ENDPOINTS.md)** — the complete catalog of every service and method
  with their request/response message types.
- **[client.py](client.py)** — a tiny, dependency-light reference client
  (framing + protobuf encode/decode) you can copy to call the API.

> Transport is **gRPC-Web with binary protobuf**. These docs describe the wire
> format directly so you can call the API from any language, not just with a
> generated gRPC-Web stub.

## Quick example

```python
from client import RootClient

c = RootClient(access_token="<ACCESS_TOKEN>")
print(c.whoami())                       # your username
for name, cid in c.list_communities():  # communities you're in
    print(name)
```

## At a glance

| | |
|---|---|
| Main API host | `https://api.rootapp.com` |
| Auth / session host | `https://connect.rootapp.com` |
| Realtime (notifications) | `wss://hub-*.rootapp.com` |
| Media / voice | LiveKit (`wss://*.livekit.cloud`) |
| Transport | gRPC-Web, `application/grpc-web+proto` (binary) |
| Auth | `Authorization: Bearer <token>` |
| Path shape | `POST /<proto.package>.<Service>/<Method>` |
