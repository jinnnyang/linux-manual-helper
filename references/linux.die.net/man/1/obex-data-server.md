---
title: obex-data-server(1) - Linux man page
source: "https://linux.die.net/man/1/obex-data-server"
---

# obex-data-server(1) - Linux man page

## Name

obex-data-server - DBus service providing OBEX functionality

## Synopsis

**obex-data-server** [--no-daemon] [--system-bus]

## Description

**obex-data-server** is D-Bus service providing high-level OBEX client and server side functionality. It currently supports OPP (Object Push Profile) and FTP (File Transfer profile) profiles and Bluetooth as transport. obex-data-server exposes it's functionality through 'org.openobex' namespace in DBus Session bus.

## Options

--no-daemon
: Do not daemonize the service

--system-bus
: Use DBus System bus instead of the default Session bus

## Author

This manual page was written by Tadas Dailyda <[tadas@dailyda.com](mailto:tadas@dailyda.com)>.

## Reporting Bugs

Report bugs to [http://bugs.muiline.com](http://bugs.muiline.com/) (obex-data-server project).