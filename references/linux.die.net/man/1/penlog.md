---
title: penlog(1) - Linux man page
source: "https://linux.die.net/man/1/penlog"
---

# penlog(1) - Linux man page

## Name

penlog

## Synopsis

**penlog** server_ip server_port [my_ip]

## Example

penlog

lbhost:10000

## Description

*Penlog* reads webserver log entries from stdin and sends them using UDP to penlogd. It is intended for Apache's "reliable piped logs". To use penlog from Apache, add a command like this to the web server's *httpd.conf:*

CustomLog "|/usr/local/bin/penlog somehost 10000" common

The optional third argument is used if the server has several addresses. Penlogd uses the source address to identify the server, and it must be identical to the address configured in the command line to Pen.

## See Also

***[pen](https://linux.die.net/man/1/pen)** (1)* , ***[penlogd](https://linux.die.net/man/1/penlogd)** (1)*

## Author

Copyright © 2002 Ulric Eriksson, <[ulric@siag.nu](mailto:ulric@siag.nu)>.

## Referenced By

**[mergelogs](https://linux.die.net/man/1/mergelogs)** (1)