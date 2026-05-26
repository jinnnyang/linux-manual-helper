---
title: "imon(8): watch ISDN activities - Linux man page"
source: "https://linux.die.net/man/8/imon"
---

# imon(8) - Linux man page

## Name

imon - watch ISDN activities

## Synopsis

**imon [ -q] [-p** *phonebook* **]**

## Description

*imon* is a ncurses based utility for watching ISDN activity.

## Options

**-q**
: If this option is given, the facility of terminatig the program by pressing 'Q' is disabled and the signals SIGHUP and SIGINT are caught. This option is intended for starting imon from within an rc script with redirecting input/output to some otherwise unused virtual console at boot time.

**-p** *phonebook*
: is used to supply imon with a *phonebook* file. The format of a *phonebook* file is very simple: Every line has two elements separated by a **TAB** . The first element is a phone number which can contain wildcards. The second element is a descriptive string. For each active connection, this string is shown instead the phone number. Pressing 'S' toggles between display of strings and phone numbers. Pressing 'R' rereads the phonebook file in case of changes during program execution.

## Author

Fritz Elfert <[fritz@isdn4linux.de](mailto:fritz@isdn4linux.de)>

## See Also

***[ttyi](https://linux.die.net/man/4/ttyi)** (4)* , ***[isdnctrl](https://linux.die.net/man/8/isdnctrl)** (8)* , ***[isdninfo](https://linux.die.net/man/4/isdninfo)** (4)* .

## Referenced By

**[imontty](https://linux.die.net/man/8/imontty)** (8)