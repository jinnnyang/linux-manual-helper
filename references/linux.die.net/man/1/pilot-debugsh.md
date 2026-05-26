---
title: pilot-debugsh(1) - Linux man page
source: "https://linux.die.net/man/1/pilot-debugsh"
---

# pilot-debugsh(1) - Linux man page

## Name

pilot-debugsh - Simple debugging console for a Palm Handheld device [deprecated].

## Section

pilot-link: Tools

## Synopsis

**pilot-debugsh /dev/tty<0..n>**

## Description

*pilot-debugsh* is a commandline interface to the Palm debug monitor. Use device file */dev/tty<0..n>* to communicate with the Palm handheld. If this is not specified, *pilot-debugsh* will output a simple usage help message.

## Shell Commands

**coldboot**

Restart your Palm

**reboot**

Restart your Palm

**numdb**

Returns the number of databases on the PDA card.

**dbinfo**

Returns the names of databases on the Palm.

**quit**

Quits the debug shell.

## Usage

The program will connect to your Palm handheld and give the user an interactive prompt (a "shell") for executing debugging commands.

## Author

This manual page was written by Ludovic Rousseau <[rousseau@debian.org](mailto:rousseau@debian.org)> for the Debian GNU/Linux system.

Updated for pilot-link 0.12 by Neil Williams <[linux@codehelp.co.uk](mailto:linux@codehelp.co.uk)>

## Reporting Bugs

We have an online bug tracker. Using this is the only way to ensure that your bugs are recorded and that we can track them until they are resolved or closed. Reporting bugs via email, while easy, is not very useful in terms of accountability. Please point your browser to [http://bugs.pilot-link.org](http://bugs.pilot-link.org/): [http://bugs.pilot-link.org](http://bugs.pilot-link.org/) and report your bugs and issues there.

## Copyright

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301, USA.

## See Also

**[pilot-link](https://linux.die.net/man/7/pilot-link)** (7)