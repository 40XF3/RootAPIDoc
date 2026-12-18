#!/usr/bin/env python3
"""
Minimal reference client for the Root gRPC-Web API.

Dependencies: `requests` only.  See ROOT_API.md for the protocol this implements.

    from client import RootClient
    c = RootClient("<ACCESS_TOKEN>", "<REFRESH_TOKEN>")   # refresh optional
    print(c.whoami())
    name, community = c.list_communities()[0]
    channel = c.list_text_channels(community)[0][1]
    c.send_message(community, channel, "hello from the API")
"""
import os
import struct
import base64
import requests

API = "https://api.rootapp.com"
CONNECT = "https://connect.rootapp.com"


# --- protobuf / gRPC-web wire helpers ---
def varint(n):
    out = b""
    while True:
        b = n & 0x7F; n >>= 7
        out += bytes([b | (0x80 if n else 0)])
        if not n:
            return out

def tag(field, wt):
    return varint((field << 3) | wt)

def ld(field, payload):                       # length-delimited field
    return tag(field, 2) + varint(len(payload)) + payload

def i64(field, raw8):
    return tag(field, 1) + raw8

def idwrap(hi8, lo8):                          # 18-byte Id message {fixed64 hi, fixed64 lo}
    return i64(1, hi8) + i64(2, lo8)

def frame(msg):                                # add the 5-byte gRPC-web prefix
    return b"\x00" + struct.pack(">I", len(msg)) + msg

def read_varint(b, i):
    shift = res = 0
    while True:
        x = b[i]; i += 1
        res |= (x & 0x7F) << shift
        if not (x & 0x80):
            return res, i
        shift += 7

def unframe(buf):                              # -> list of (flags, payload)
    out, i = [], 0
    while i + 5 <= len(buf):
        flag = buf[i]
        ln = struct.unpack(">I", buf[i + 1:i + 5])[0]
        out.append((flag, buf[i + 5:i + 5 + ln]))
        i += 5 + ln
    return out

def fields(b):                                 # parse a protobuf message
    i, n, out = 0, len(b), []
    try:
        while i < n:
            t, i = read_varint(b, i)
            f, wt = t >> 3, t & 7
            if f == 0:
                break
            if wt == 0:
                v, i = read_varint(b, i); out.append((f, 0, v))
            elif wt == 1:
                out.append((f, 1, b[i:i + 8])); i += 8
            elif wt == 2:
                ln, i = read_varint(b, i); out.append((f, 2, b[i:i + ln])); i += ln
            elif wt == 5:
                out.append((f, 5, b[i:i + 4])); i += 4
            else:
                break
    except Exception:
        pass
    return out

def get(fs, no):
    for f, wt, v in fs:
        if f == no:
            return (wt, v)
    return None

def getall(fs, no):
    return [(wt, v) for f, wt, v in fs if f == no]

def mention_id(hi8, lo8):                      # for root://user/<id> etc.
    return base64.urlsafe_b64encode(hi8[::-1] + lo8[::-1]).decode().rstrip("=")


class RootClient:
    def __init__(self, access_token, refresh_token=""):
        self.access = access_token.strip()
        self.refresh = (refresh_token or "").strip()

    def _headers(self):
        return {"Content-Type": "application/grpc-web+proto", "X-Grpc-Web": "1",
                "Accept": "application/grpc-web+proto", "Origin": "https://web.rootapp.com",
                "Authorization": "Bearer " + self.access, "User-Agent": "root-api-client"}

    def refresh_token(self):
        """Mint a new access token from the refresh token. Returns True on success."""
        if not self.refresh:
            return False
        h = {"Content-Type": "application/grpc-web+proto", "X-Grpc-Web": "1",
             "Accept": "application/grpc-web+proto", "Origin": "https://web.rootapp.com",
             "x-root-refresh-token": self.refresh, "User-Agent": "root-api-client"}
        r = requests.post(f"{CONNECT}/connect.ConnectService/RefreshToken",
                          data=frame(b""), headers=h, timeout=30)
        if r.status_code != 200:
            return False
        if r.headers.get("x-root-refresh-token"):
            self.refresh = r.headers["x-root-refresh-token"]
        for flag, payload in unframe(r.content):
            if not (flag & 0x80):
                f = get(fields(payload), 1)           # client_token
                if f and f[0] == 2:
                    self.access = f[1].decode()
                    return True
        return False

    def call(self, method, body=b"", _retried=False):
        r = requests.post(f"{API}/{method}", data=frame(body), headers=self._headers(), timeout=30)
        if r.status_code == 401 and not _retried and self.refresh_token():
            return self.call(method, body, _retried=True)
        if r.status_code == 401:
            raise RuntimeError("unauthorized (token expired / refresh failed)")
        status = r.headers.get("grpc-status")
        data = b""
        for flag, payload in unframe(r.content):
            if not (flag & 0x80):
                data = payload
            else:
                for line in payload.decode("utf-8", "replace").splitlines():
                    if line.lower().startswith("grpc-status:"):
                        status = line.split(":", 1)[1].strip()
        if status not in (None, "0"):
            raise RuntimeError(f"{method} -> grpc-status {status}")
        return data

    # --- convenience wrappers ---
    def whoami(self):
        fs = fields(self.call("root.UserGrpcService/GetSelf"))
        f = get(fs, 11)
        return f[1].decode("utf-8", "replace") if (f and f[0] == 2) else "unknown"

    def list_communities(self):
        out = []
        for _, entry in getall(fields(self.call("root.CommunityGrpcService/ListMine")), 10):
            inner = get(fields(entry), 10)
            if not inner:
                continue
            fs = fields(inner[1]); idf = get(fs, 3); namef = get(fs, 6)
            if idf and namef and idf[0] == 2:
                sub = fields(idf[1]); hi = get(sub, 1); lo = get(sub, 2)
                if hi and lo:
                    out.append((namef[1].decode("utf-8", "replace"), (hi[1], lo[1])))
        return out

    def list_text_channels(self, community):
        body = ld(10, idwrap(*community)) + tag(11, 0) + varint(1)
        out = []
        for _, group in getall(fields(self.call("root.ChannelGroupGrpcService/List", body)), 10):
            for _, chan in getall(fields(group), 15):
                cfs = fields(chan); namef = get(cfs, 13); idf = get(cfs, 12)
                if namef and idf and namef[0] == 2 and idf[0] == 2 and len(idf[1]) == 18:
                    sub = fields(idf[1]); hi = get(sub, 1); lo = get(sub, 2)
                    if hi and lo:
                        out.append((namef[1].decode("utf-8", "replace"), (hi[1], lo[1])))
        return out

    def send_message(self, community, channel, content):
        client_id = idwrap(b"\x1e" + os.urandom(7), os.urandom(8))   # 0x1e = client-msg-id tag
        body = (ld(1, ld(4, client_id)) + ld(10, idwrap(*channel)) +
                ld(11, idwrap(*community)) + ld(12, ld(1, content.encode("utf-8"))) +
                tag(15, 0) + varint(1))
        self.call("root.v2.MessageGrpcService/Create", body)


if __name__ == "__main__":
    import sys
    c = RootClient(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ROOT_TOKEN", ""))
    print("you are:", c.whoami())
    for name, cid in c.list_communities():
        print("community:", name)
