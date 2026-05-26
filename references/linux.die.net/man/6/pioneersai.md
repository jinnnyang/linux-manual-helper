---
title: "pioneersai(6): AI player for Pioneers - Linux man page"
source: "https://linux.die.net/man/6/pioneersai"
---

# pioneersai(6) - Linux man page

## Name

pioneersai - AI player for Pioneers

## Synopsis

**pioneersai** [ **-s** *server* ] [ **-p** *port* ] [ **-n** *name* ]

: [ **-a** *algorithm* ] [ **-t** *milliseconds* ] [ **-c** ]

## Description

This manual page documents briefly the **pioneersai** command.

**Pioneers** is an emulation of the Settlers of Catan board game which can be played over the internet. This is an AI player implementation that can take part in Pioneers games.

## Options

**-s** *server*

Connect to a pioneers game running on *server* .

**-p** *port*

Connect to a pioneers game running on *port* .

**-n** *name*

Specify *name* of AI player. Leave absent for a random name.
**-a** *algorithm*
: Specify *algorithm* of AI player. The only possible value is "greedy"

**-t** *milliseconds*
: Time to wait between turns, in *milliseconds* . Default is 1000.

**-c**

Do not chat with other players.

## Environment

The default settings of the AI can be influenced with the following environment variable:

**PIONEERS_DIR**
: The path to the file with player names. If it is not set, the default installation path will be used.

## Files

**/usr/share/games/pioneers/computer_names**

: A list of names the AI can use

## Author

This manual page was written by Jeff Breidenbach <[jab@debian.org](mailto:jab@debian.org)>, and updated by Roland Clobus <[rclobus@bigfoot.com](mailto:rclobus@bigfoot.com)>. Pioneers was written by Dave Cole <[dave@dccs.com.au](mailto:dave@dccs.com.au)>, Andy Heroff <[aheroff@mediaone.net](mailto:aheroff@mediaone.net)>, and Roman Hodek <[roman@hodek.net](mailto:roman@hodek.net)>, with contributions from many other developers on the Internet; see the AUTHORS file in the pioneers distribution for a complete list of contributing authors.

## See Also

****[pioneers](https://linux.die.net/man/6/pioneers)** (6)** , ****[pioneers-server-gtk](https://linux.die.net/man/6/pioneers-server-gtk)** (6)** , ****[pioneers-server-console](https://linux.die.net/man/6/pioneers-server-console)** (6)**