# Root API — Reference

The Root client talks to the backend over **gRPC-Web** using **binary protobuf**.
This document explains the wire conventions, authentication, how identifiers
work, the error model, and then documents the common endpoints in detail.

A full list of every service/method is in [ENDPOINTS.md](ENDPOINTS.md).
A minimal reference client is in [client.py](client.py).

---

## 1. Transport & conventions

Every call is an HTTP/2 `POST` to:

```
https://api.rootapp.com/<proto.package>.<Service>/<Method>
```

Authentication/session calls go to `https://connect.rootapp.com` instead
(service `connect.ConnectService`).

### Request headers

| Header | Value |
|---|---|
| `Content-Type` | `application/grpc-web+proto` |
| `X-Grpc-Web` | `1` |
| `Authorization` | `Bearer <access token>` (omit only for sign-in) |
| `Grpc-Timeout` | e.g. `30000m` (optional) |
| `Origin` | `https://web.rootapp.com` |

> The server only accepts the **binary** gRPC-Web content type. The base64
> text variant (`application/grpc-web-text`) is rejected at the edge with
> `403 Invalid request`.

### Message framing

The body is one gRPC-Web **frame**:

```
┌────────┬────────────────────┬─────────────────────┐
│ 1 byte │ 4 bytes (uint32 BE)│ N bytes             │
│ flags  │ message length     │ protobuf message    │
└────────┴────────────────────┴─────────────────────┘
```

- `flags = 0x00` for a normal message.
- An empty request message is therefore the 5 bytes `00 00 00 00 00`.

The **response** body is one or more frames concatenated. A frame whose high
flag bit is set (`flags & 0x80`) is the **trailer** (text, e.g.
`grpc-status: 0\r\n`); any other frame is a protobuf response message.

### Status

`grpc-status` is returned as an HTTP header and/or in the trailer frame.

| Code | Meaning | Seen when |
|---|---|---|
| `0` | OK | success |
| `2` | internal / unknown (`root-error`) | handler threw (e.g. bad/duplicate input) |
| `3` | invalid argument (`root-error`) | wrong/missing fields |
| `7` | permission denied | you lack permission on that resource |
| `9` | failed precondition | e.g. missing Turnstile token on sign-in |
| `13` | internal (`Incomplete message`) | malformed/empty request body |
| `16` | unauthenticated | — |

HTTP-level: `401` for a missing/expired token (before gRPC runs); `403 Invalid
request` for an unsupported content type or malformed edge request.

---

## 2. Authentication

### 2.1 Access tokens

All authenticated calls send `Authorization: Bearer <access token>`. Tokens are
opaque strings and **expire after a few hours**.

### 2.2 Sign in — `connect.ConnectService/PasswordSignIn`

Host: `connect.rootapp.com`. Request carries the username, password, device
metadata, and a **Cloudflare Turnstile token**. Sign-in is gated by Turnstile:
a request without a valid Turnstile token fails with `grpc-status 9` and a
`Turnstile-Challenge-Url` response header.

On success the response provides:
- the **access token** (in the response message), and
- a **refresh token** in the `X-Root-Refresh-Token` response header, and
- the realtime hub URL (`wss://hub-N.rootapp.com/notifications`).

> Because of Turnstile, sign-in is intended to be performed interactively in a
> browser. Server-to-server clients should reuse a token obtained that way and
> keep it alive with the refresh endpoint below.

### 2.3 Refresh — `connect.ConnectService/RefreshToken`

Host: `connect.rootapp.com`. **Not** Turnstile-gated.

- Request: **empty** message (`00 00 00 00 00`), with header
  `x-root-refresh-token: <refresh token>`.
- Response message field **`#1 client_token`** = a fresh access token.
- A rotated refresh token may be returned in the `x-root-refresh-token`
  **response** header — persist it for next time.

Typical pattern: on any `401`, call `RefreshToken`, swap in the new access
token, and retry the original request once.

---

## 3. Identifiers

Most objects are identified by a **16-byte ID** encoded as a protobuf message
with two fixed64 fields:

```proto
message Id { fixed64 hi = 1; fixed64 lo = 2; }   // 18 bytes on the wire
```

On the wire that is: `09 <8 bytes hi> 11 <8 bytes lo>`.

### Entity type tag

The **first byte** of an ID encodes the entity type:

| First byte | Entity |
|---|---|
| `0x01` | user |
| `0x02` | community |
| `0x03` | message |
| `0x04` | channel / channel-container |
| `0x05` | channel group |
| `0x0b` | role |
| `0x1e` | client-generated message id (idempotency nonce) |
| `0x2d` | cosmetic |

### `root://` URI form

Some places (mentions, assets) reference an entity by a string URI whose id is
**base64url of the 16 raw bytes with each half byte-reversed**:

```
id_string = base64url( hi[::-1] + lo[::-1] )        # strip '=' padding
```

Examples: `root://user/<id_string>`, `root://asset/<id_string>`,
`root://role/All` (@everyone), `root://role/Here` (@here).

---

## 4. Common endpoints

Field numbers below are given as `#N`. `Id` means the 18-byte ID message from §3.

### 4.1 `root.UserGrpcService/GetSelf`
Empty request. Returns the current user.

Response (partial): `#10 Id` (your user id), `#11 username`, `#12 email`,
`#13 avatar uri`, `#21 display name`, plus cosmetics/status.

### 4.2 `root.UserGrpcService/GetExtendedUsersById`
Request: repeated `#10 Id` (one per user). Returns public profiles.

### 4.3 `root.CommunityGrpcService/ListMine`
Empty request. Returns the communities you belong to (repeated `#10` membership
entries; each nests the community object with `#3 Id`, `#6 name`, `#7 color`,
`#8 icon uri`).

### 4.4 `root.CommunityGrpcService/Get`
Request: `#10 Id` (community). Response community object: `#4 Id`, `#7 name`,
`#8 color`, `#9 icon uri`, settings.

### 4.5 `root.ChannelGroupGrpcService/List`
Request: `#10 Id` (community), `#11 = 1`.

Response: repeated `#10` **channel groups**; each group has `#10 community Id`,
`#11 group Id`, `#12 group name`, and repeated `#15` **channels**. Each channel:
`#10 community Id`, `#11 group Id`, `#12 channel Id`, `#13 channel name`.

### 4.6 `root.CommunityMemberGrpcService/Search`
Request: `#10 Id` (community), plus paging flags `#15=1 #16=1 #18=<limit> #19=4`.
Response: repeated member entries, each with `#10 Id` (user) and `#11 username`.

### 4.7 `root.CommunityRoleGrpcService/List`
Request: `#10 Id` (community). Response: repeated `#10` roles. Each role:
`#10 role Id`, `#11`/`#12` permission sets (a field is present-and-`1` per
granted permission), `#13 name`, `#14 color`, and **`#17 = 1` when the role is
self-assignable**.

### 4.8 Roles: add to a member
- `root.CommunityMemberRoleGrpcService/AddSelf` — request `#10 community Id`,
  `#11 role Id`. Only succeeds for roles marked self-assignable (`#17`).
- `root.CommunityMemberRoleGrpcService/Add` (moderator) — request
  `#10 community Id`, `#11 role Id`, `#12 member Id`. Requires manage-roles
  permission.

### 4.9 `root.v2.MessageGrpcService/Create`
Post a message to a channel.

Request:
| Field | Meaning |
|---|---|
| `#1` → `#4 Id` | client message id (idempotency nonce). First byte **must be `0x1e`**; the rest may be random. The server assigns the real id. |
| `#10 Id` | channel / container id |
| `#11 Id` | community id |
| `#12` → `#1 string` | message content |
| `#15 = 1` | message type (normal) |

Response: `#10 Id` = the server-assigned message id.

**Mentions / pings** — put inline markdown in the content:
- user: `[@name](root://user/<id_string>)` (see §3 for `id_string`)
- everyone: `[@everyone](root://role/All)`
- here: `[@here](root://role/Here)`

**GIFs / images** — just put the media URL as the content (e.g. a Tenor/Klipy
`.gif` URL); the client embeds it. No attachment object is required.

> Content is sanitized server-side: dangerous link schemes (e.g. `javascript:`)
> are rewritten before storage.

### 4.10 `root.v2.MessageGrpcService/Get`
Request: `#1`→`#4 Id` (request nonce), `#10 Id` (channel), `#11 Id` (community),
`#12 Id` (message). The server enforces that the message belongs to that
channel+community and that you are a member — a mismatched container returns
`grpc-status 3` with no data.

Response: `#10` message object — `#1` sequence number, `#3` community, `#4`
channel, `#5` author Id, `#6` message Id, `#10` content, `#11` type.

### 4.11 `root.v2.MessageGrpcService/List`
Request: `#10 Id` (channel), `#11 Id` (community), `#12` direction/limit,
optional `#13 {#1 seconds, #2 nanos}` cursor timestamp. Returns recent messages.

Other message ops (same service): `Delete`, `Edit`, `PinCreate`/`PinDelete`/`PinList`,
`ReactionCreate`/`ReactionDelete`, `Search`, `SetTypingIndicator`, `SetViewTime`.

### 4.12 `root.DirectMessageGrpcService`
- `List` — your DM conversations.
- `Create` — request `#1`→`#4 Id` (nonce) then the participant user `Id`s
  (`#10`, `#11`, …). Returns the DM container; post into it with
  `v2.MessageGrpcService/Create` using that container id as `#10`.

### 4.13 `root.AssetGrpcService/Get`
Request: repeated `#1 string` = `root://asset/<id_string>` references.

Response (per asset): the asset uri and a set of **signed, time-limited**
Cloudflare Images URLs (`https://imagedelivery.net/.../{variant}?exp=…&sig=…`)
for variants `placeholder` / `public` / `small` / `thumb`, each with width/height,
plus a tiny inline preview (blurhash/thumbhash bytes).

### 4.14 `root.UserCosmeticGrpcService`
- `List` — request `#10 string` locale (e.g. `en-us`). Returns the cosmetic
  catalog: each entry `#1 Id`, `#2 type`, `#3 {name}`, `#4 {description}`.
- `Claim` — request `#1`→`#4 Id` (nonce), `#10 Id` (cosmetic).
- `SetActive`, `SetFavorite`, `ListByUser`, bundles, etc.

---

## 5. Minimal client

See [client.py](client.py) for a dependency-light client that implements the
framing and protobuf encode/decode used above. Core helpers:

```python
frame(msg)         # add the 5-byte gRPC-web prefix
unframe(buf)       # split a response into (flags, payload) frames
idwrap(hi8, lo8)   # build an 18-byte Id message
mention_id(hi8,lo8)# base64url(hi[::-1]+lo[::-1]) for root:// URIs
```

A full example (send a message with an @everyone ping and a GIF):

```python
c = RootClient(access_token="<ACCESS_TOKEN>", refresh_token="<REFRESH_TOKEN>")
name, community = c.list_communities()[0]
channel = c.list_text_channels(community)[0][1]
content = "[@everyone](root://role/All) standup in 5\nhttps://media.tenor.com/....gif"
c.send_message(community, channel, content)
```

---

*Generated as developer documentation for the Root gRPC-Web API. Field numbers
were determined from the live wire format and may omit fields not covered here;
the message-type names for every method are listed in [ENDPOINTS.md](ENDPOINTS.md).*
