---
title: "wpa_gui(8): WPA Graphical User Interface - Linux man page"
source: "https://linux.die.net/man/8/wpa_gui"
---

# wpa_gui(8) - Linux man page

## Name

wpa_gui - WPA Graphical User Interface

## Synopsis

**wpa_gui** [ **-p *path to ctrl sockets*** ] [ **-i *ifname*** ] [ **-t** ]

## Overview

wpa_gui is a QT graphical frontend program for interacting with wpa_supplicant. It is used to query current status, change configuration and request interactive user input.

wpa_gui supports (almost) all of the interactive status and configuration features of the command line client, wpa_cli. Refer to the wpa_cli manpage for a comprehensive list of the interactive mode features.

## Command Arguments

**-p path**
: Change the path where control sockets should be found.

**-i ifname**
: Specify the interface that is being configured. By default, choose the first interface found with a control socket in the socket path.

**-t**
: Start program in the system tray only (if the window manager supports it). By default the main status window is shown.

## See Also

***[wpa_cli](https://linux.die.net/man/8/wpa_cli)** (8) **[wpa_supplicant](https://linux.die.net/man/8/wpa_supplicant)** (8)*

## Legal

wpa_supplicant is copyright (c) 2003-2007, Jouni Malinen <[j@w1.fi](mailto:j@w1.fi)> and contributors. All Rights Reserved.

This program is dual-licensed under both the GPL version 2 and BSD license. Either license may be used at your option.