---
title: "telnet-proxy(1): create TELNET debugging proxy - Linux man page"
source: "https://linux.die.net/man/1/telnet-proxy"
---

# telnet-proxy(1) - Linux man page

## Name

telnet-proxy - create a TELNET debugging proxy

## Synopsis

**telnet-proxy** < **remote address** > < **remote port** > < **local port** >

## Description

**telnet-proxy** creates a single-connection proxy listening on *local port* which forwards connections to *remote address* on port *remote port* . All TELNET commands will be logged to **stdout** for debugging purposes.

Only a single active connection is allowed at any given time. However, after a client has disconnected, another client may connect through the proxy.

**telnet-proxy** is capable of transparently decoding and reencoding streams compressed with MCCP2. It also includes specialized decoders and debug output for NEW-ENVIRON, TTYPE, ZMP, and MSSP subnegotiation commands.

## See Also

***[telnet-chatd](https://linux.die.net/man/1/telnet-chatd)** (1)* , ***[telnet-client](https://linux.die.net/man/1/telnet-client)** (1)* , ***[telnet](https://linux.die.net/man/1/telnet)** (1)*