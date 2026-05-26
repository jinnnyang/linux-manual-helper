---
title: "gnocatanai(6): AI player for Gnocatan - Linux man page"
source: "https://linux.die.net/man/6/gnocatanai"
---

# gnocatanai(6) - Linux man page

## Name

Gnocatanai - AI player for Gnocatan

## Synopsis

**gnocatanai** [ **-s** *server* ] [ **-p** *port* ] [ **-n** *name* ]

: [ **-a** *algorithm* ] [ **-t** *milliseconds* ] [ **-c** ]

## Description

This manual page documents briefly the **gnocatanai** command.

**Gnocatan** is an emulation of the Settlers of Catan board game which can be played over the internet. This is an AI player implementation that can take part in Gnocatan games.

## Options

**-s** *server*

Connect to a gnocatan game running on *server* .

**-p** *port*

Connect to a gnocatan game running on *port* .

**-n** *name*

Specify *name* of AI player. Leave absent for a random name.
**-a** *algorithm*
: Specify *algorithm* of AI player. The only possible value is "greedy"

**-t** *milliseconds*
: Time to wait between turns, in *milliseconds* . Default is 1000.

**-c**

Do not chat with other players.

## Author

This manual page was written by Jeff Breidenbach <[jab@debian.org](mailto:jab@debian.org)>. Gnocatan was written by Dave Cole <[dave@dccs.com.au](mailto:dave@dccs.com.au)>, Andy Heroff <[aheroff@mediaone.net](mailto:aheroff@mediaone.net)>, and Roman Hodek <[roman@hodek.net](mailto:roman@hodek.net)>, with contributions from many other developers on the Internet; see the AUTHORS file in the gnocatan distribution for a complete list of contributing authors.

## See Also

****[gnocatan](https://linux.die.net/man/6/gnocatan)** (6)** , ****[gnocatan-server-gtk](https://linux.die.net/man/6/gnocatan-server-gtk)** (6)** , ****[gnocatan-server-console](https://linux.die.net/man/6/gnocatan-server-console)** (6)**