---
title: "gnome-smproxy(1): Session Manager Proxy - Linux man page"
source: "https://linux.die.net/man/1/gnome-smproxy"
---

# gnome-smproxy(1) - Linux man page

## Name

gnome-smproxy - Session Manager Proxy.

## Synopsis

**gnome-smproxy** [ **--sm-config-prefix *[prefix]*** ] [ **--sm-client-id *[id]*** ] [ **--debug** ]

## Description

X11R5 SM compliant apps are handled by **gnome-smproxy** and delay their connections to gnome-session until they map their first windows on the X display. They may well have completed any initialization steps by then.

## Options

**--sm-config-prefix prefix**
: The prefix path.

**--sm-client-id id**
: The client id.

**--debug**
: Enable debugging.

## Author

This manual page was written by Christian Marillat <[marillat@debian.org](mailto:marillat@debian.org)> for the Debian GNU/Linux system (but may be used by others).