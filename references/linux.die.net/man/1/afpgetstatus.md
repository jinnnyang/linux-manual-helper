---
title: afpgetstatus(1) - Linux man page
source: "https://linux.die.net/man/1/afpgetstatus"
---

# afpgetstatus(1) - Linux man page

## Name

afpgetstatus - Get simple status information from an AFP server without logging into it.

## Synopsis

*afpgetstatus [afp_url|ipaddress[:port]]R*

## Description

afpcmd is a command-line tool that parses and prints the status information of an AFP server. It does this without having to login to a server.

It is a response to the DSI GetStatus request (which is the same as the AFP FPGetSrvrInfo).

It only handles IPv4 addresses.

## Options

**afp_url** an AFP url in the form of *afp://servername:port/* . Any other AFP url fields (username, volume name, etc) are ignored.

**ipaddress** the IP address of the server

**port** the TCP port to connect to (optional)

## Reporting Bugs

Report bugs to the [afpfs-ng-devel@sf.net](mailto:afpfs-ng-devel@sf.net) mailing list.

## See Also

***[afpcmd](https://linux.die.net/man/1/afpcmd)** (1)*