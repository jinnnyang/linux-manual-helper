---
title: "knock(1): port-knock client - Linux man page"
source: "https://linux.die.net/man/1/knock"
---

# knock(1) - Linux man page

## Name

knock - port-knock client

## Synopsis

**knock [options] <host> <port[:proto]> [port[:proto]] ...**

## Description

**knock** is a *port-knock* client. It sends TCP/UDP packets to each specified *port* on *host* , creating a special knock sequence on the listening server (see the **knockd** manpage for more info on this).

## Options

**-u, --udp**
: Make all port hits use UDP (default is TCP). If you want each port to use a different protocol (TCP or UDP), then you can specify the protocol on a per-port basis. See the example below.

**-v, --verbose**
: Output verbose status messages.

**-V, --version**
: Display the version.

**-h, --help**
: Syntax help.

## Examples

```
knock myserver.example.com 123:tcp 456:udp 789:tcp
knock -u myserver.example.com 8284 4721 18592 42912
```

## See Also

**knockd** is the accompanying port-knock server.

## Author

```
Judd Vinet <jvinet@zeroflux.org>
```