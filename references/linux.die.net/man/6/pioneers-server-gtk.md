---
title: pioneers-server-gtk(6) - Linux man page
source: "https://linux.die.net/man/6/pioneers-server-gtk"
---

# pioneers-server-gtk(6) - Linux man page

## Name

pioneers-server-gtk - graphical game server for Pioneers

## Synopsis

**pioneers-server-gtk** [ *options* ]

## Description

This manual page documents briefly the **pioneers-server-gtk** command.

**Pioneers** is an implementation of the popular, award-winning "Settlers of Catan" board game for the GNOME desktop environment. It uses a client/server model for networked play of between two and eight players. This program provides a GUI-configurable stand-alone server which you connect to from **pioneers** itself.

## Options

Pioneers accepts the standard GTK+/GNOME commandline options.

## Environment

The default settings of the server can be influenced with the following three environment variables:

**PIONEERS_META_SERVER**
: The hostname of the meta-server when no meta-server is specified in the user interface. (The settings file takes precedence)

**PIONEERS_SERVER_NAME**
: The hostname of the server. If it is not set, the hostname is determined by *****[hostname](https://linux.die.net/man/1/hostname)** (1)*** . (The settings file takes precedence)

**PIONEERS_DIR**
: The path to the game definition files. If it is not set, the default installation path will be used.

## Files

**/usr/share/games/pioneers/*.game**

> Game definitions

**/usr/share/pixmaps/pioneers-server.png**

> Game icon

**$HOME/.config/pioneers-server**

> Saved settings

## Author

This manual page was written by Steve Langasek <[vorlon@debian.org](mailto:vorlon@debian.org)>, and updated by Roland Clobus <[rclobus@bigfoot.com](mailto:rclobus@bigfoot.com)>. Pioneers was written by Dave Cole <[dave@dccs.com.au](mailto:dave@dccs.com.au)>, Andy Heroff <[aheroff@mediaone.net](mailto:aheroff@mediaone.net)>, and Roman Hodek <[roman@hodek.net](mailto:roman@hodek.net)>, with contributions from many other developers on the Internet; see the AUTHORS file in the pioneers distribution for a complete list of contributing authors.

## See Also

*****[pioneers](https://linux.die.net/man/6/pioneers)** (6)*** , *****[pioneers-server-console](https://linux.die.net/man/6/pioneers-server-console)** (6)*** , *****[pioneersai](https://linux.die.net/man/6/pioneersai)** (6)***

## Referenced By

**[pioneers-meta-server](https://linux.die.net/man/6/pioneers-meta-server)** (6)