---
title: bssh(1) - Linux man page
source: "https://linux.die.net/man/1/bssh"
---

# bssh(1) - Linux man page

## Name

bssh/bvnc/bshell - Browse for SSH/VNC servers on the local network

## Synopsis

**bssh**

bvnc

bshell

## Description

bssh/bvnc/bshell browses for SSH/VNC servers on the local network, shows them in a GUI for the user to select one and finally calls ssh/vncviewer after a selection was made.

If the binary is called as bssh only ssh servers will be shown. If the binary is called as bvnc only VNC servers will be shown. If the binary is called as bshell both VNC and SSH servers are shown.

## Options

**-s | --ssh**
: Browse for SSH servers (and only SSH servers) regardless under which name the binary is called.

**-v | --vnc**
: Browse for VNC servers (and only VNC servers) regardless under which name the binary is called.

**-S | --shell**
: Browse for both VNC and SSH servers regardless under which name the binary is called.

**-d | --domain=** *DOMAIN*
: Browse in the specified domain. If omitted bssh/bvnc/bshell will browse in the default browsing domain (usually .local)

**-h | --help**
: Show help.

## Authors

The Avahi Developers <avahi (at) lists (dot) freedesktop (dot) org>; Avahi is available from ***[http://avahi.org/](http://avahi.org/)***

## See Also

*****[avahi-browse](https://linux.die.net/man/1/avahi-browse)** (1)*** , *****[ssh](https://linux.die.net/man/1/ssh)** (1)*** , *****[vncviewer](https://linux.die.net/man/1/vncviewer)** (1)***

## Comments

This man page was written using *****xml2man** (1)*** by Oliver Kurth.