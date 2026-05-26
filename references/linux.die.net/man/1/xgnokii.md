---
title: xgnokii(1) - Linux man page
source: "https://linux.die.net/man/1/xgnokii"
---

# xgnokii(1) - Linux man page

## Name

xgnokii - graphical interface of the gnokii telephone toolkit

## Synopsis

**xgnokii**

## Description

**xgnokii** is a fancy graphical interface for libgnokii. It uses the settings in the [global] section of the configuration file of *****[gnokii](https://linux.die.net/man/1/gnokii)** (1)*** **.**

You can assume that your phone is supported, however there are rare cases that you will get very limited functionality with **xgnokii** .

**xgnokii** can save contacts in vCard format (thanks to Pavel Machek <pavel at ucw dot cz>) if you add .vcard or .gcrd extension (case sensitive) to the file name in the export contacts dialog.

**gnokii** is a multiple systems tool suite and (eventually) modem/fax driver for the mobile phones.

**gnokii** at the beginning was designed to support Nokia phones. At the moment it supports most of the Nokia mobiles and also supports other phones that understand AT commands.

## Diagnostics

Various error messages are printed to STDERR when xdebug = on is set in gnokii config file

## Bugs

This man page is too short. See more details in gnokii man page.

## Author

Jan Derfinak is the author of the **xgnokii** .

Hugh Blemings <hugh at blemings dot org> and Pavel Janik ml. <Pavel.Janik at suse dot cz> and Pawel Kot <gnokii at gmail dot com> are the authors of the gnokii tool suite.

This manual page was written by Daniele Forsi <daniele at forsi dot it> changing the manual page written by Erik Rossen <rossen at freesurf dot ch>.

See also Docs/CREDITS from the gnokii sources.

## Copying

This program is distributed under the GNU Public License Version 2, or (at your option) any later version.

## See Also

***[gnokii](https://linux.die.net/man/1/gnokii)** (1)* , ***gnokiid** (1)*