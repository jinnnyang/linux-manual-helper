---
title: pilot-clip(1) - Linux man page
source: "https://linux.die.net/man/1/pilot-clip"
---

# pilot-clip(1) - Linux man page

## Name

pilot-clip - Get or Set the Palm Clipboard contents from STDOUT/STDIN.

## Section

pilot-link: Userland conduits

## Synopsis

*pilot-clip* [ **-p** | **--port** < **port** >] [ **--version** ] [ **-q** | **--quiet** ] [ **-?** | **--help** ] [ **--usage** ] [ **-g** | **--get** ] [ **-s** | **--set** ]

## Description

*pilot-clip* is used to get or set the Palm Clipboard contents from STDOUT/STDIN. You must provide one of -g or -s.

## Commands

You must provide one of **-g** or **-s** .

**-g** , **--get**

Get the contents of the clipboard and pass to STDOUT.

**-s** , **--set**

Set the clipboard to STDIN.

## Options

**Conduit Options**

**-p** , **--port** < **port** >

Use device file < *port* > to communicate with the Palm handheld. If this is not specified, *pilot-clip* will look for the *$PILOTPORT* environment variable. If neither are found or supplied, *pilot-clip* will print the usage information.

**-q** , **--quiet**

Suppress 'Hit HotSync button' message

**-v** , **--version**

Display version of *pilot-clip* and exit without connecting.

**Help Options**

**-h** , **--help**

Display the help synopsis for *pilot-clip* and exit without connecting.

**--usage**

Display a brief usage message and exit without connecting.

## Author

This manual page was written by Neil Williams <[linux@codehelp.co.uk](mailto:linux@codehelp.co.uk)>

## Reporting Bugs

We have an online bug tracker. Using this is the only way to ensure that your bugs are recorded and that we can track them until they are resolved or closed. Reporting bugs via email, while easy, is not very useful in terms of accountability. Please point your browser to [http://bugs.pilot-link.org](http://bugs.pilot-link.org/): [http://bugs.pilot-link.org](http://bugs.pilot-link.org/) and report your bugs and issues there.

## Copyright

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301, USA.

## See Also

**[pilot-link](https://linux.die.net/man/7/pilot-link)** (7).