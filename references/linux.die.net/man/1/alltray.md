---
title: "alltray(1): Dock any program into system tray - Linux man page"
source: "https://linux.die.net/man/1/alltray"
---

# alltray(1) - Linux man page

## Name

AllTray - Dock any program into the system tray.

## Synopsis

**alltray** [program] **[options]**

## Description

With **AllTray** you can dock any application with no native tray icon(like Evolution, Thunderbird, Terminals) into the system tray. A high-light feature is that a click on the "close" button will minimize back to system tray.It works well with Gnome, KDE, XFCE 4*, Fluxbox* and WindowMaker*. Xmms is supported in particular.

*no drag n drop support.

## Options

These programs follow the usual GNU command line syntax, with long options starting with two dashes ('-'). A summary of options is included below.

**-h --help**
: Show summary of options.

**-v --version**
: Show version of program.

**-d --debug**
: Show debug messages.

**-s --show**
: Do not hide window after start.

**-i --icon**
: Use a PNG image as an icon.

**-l --large_icons**
: allow large icons (> 24x24).

**-st --sticky**
: visible on all workspaces.

**-x --borderless**
: Remove windows decorations border, title, frame... from parent.

**-m --menu**
: Add entry "menu text:command" to popdown menu.

**-t --title**
: Show title change for <sec> seconds. Probably most usefull for xmms.

**-g --geometry**
: initial position. see man X.

## Homepage

[http://alltray.sourceforge.net](http://alltray.sourceforge.net/)

## Author

This manual page was written by Carlos C Soto <[csoto@sia-solutions.com](mailto:csoto@sia-solutions.com)> for the GNU/Linux system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.

AllTray (C) 2005, Jochen Baier <[email@jochen-baier.de](mailto:email@jochen-baier.de)>