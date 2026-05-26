---
title: "ldm(1): display manager for LTSP - Linux man page"
source: "https://linux.die.net/man/1/ldm"
---

# ldm(1) - Linux man page

## Name

ldm - a display manager for LTSP

## Synopsis

*ldm* <vt[1-N]> <:[0-N]>

## Description

***ldm** (1)* starts an X server and presents the user with a login screen, similar to the ***[gdm](https://linux.die.net/man/1/gdm)** (1)* login prompt. instead of using the XDMCP protocol, ***ldm** (1)* uses ***[ssh](https://linux.die.net/man/1/ssh)** (1)* connect to remote servers, then starts an Xsession either via ***[ssh](https://linux.die.net/man/1/ssh)** (1)* X forwarding, or direct TCP/IP connection.

It was designed for the LTSP project, but could be used in a non-ltsp environment as well.

## Options

<vt[1-N]> tty where ldm will run

<:[0-N]> X display that ldm uses.

## Resources

[http://ltsp.org](http://ltsp.org/)

## Copying

Copyright © 2007 Canonical Ltd. Copyright © 2007 LTSP.org.

> ```
> This program is Free software; you can redistribute it and/or modify
> it under the terms of the GNU General Public License as published by
> the Free Software Foundation; either version 2 of the License, or
> (at your option) any later version.
> ```

> ```
> This program is distributed in the hope that it will be useful,
> but WITHOUT ANY WARRANTY; without even the implied warranty of
> MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
> GNU General Public License for more details.
> ```

> ```
> You should have received a copy of the GNU General Public License
> along with this program; if not, write to the Free Software
> Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA
> 02110-1301 USA
> ```