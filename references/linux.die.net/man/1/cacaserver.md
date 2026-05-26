---
title: "cacaserver(1): telnet server for libcaca - Linux man page"
source: "https://linux.die.net/man/1/cacaserver"
---

# cacaserver(1) - Linux man page

## Name

cacaserver - telnet server for libcaca

## Synopsis

**cacaserver**

## Description

**cacaserver** reads libcaca animation files in its standard input and serves them as ANSI art on network port 51914. These animations can be created by any libcaca program by setting the **CACA_DRIVER** environment variable to **raw** and piping the program's standard output to **cacaserver.**

Clients can then connect to port 51914 using **telnet** or **netcat** to see the output.

## Example

CACA_DRIVER=raw cacademo | cacaserver

telnet localhost 51914

## See Also

***[cacaplay](https://linux.die.net/man/1/cacaplay)** (1)*

## Author

This manual page was written by Sam Hocevar <[sam@zoy.org](mailto:sam@zoy.org)>.