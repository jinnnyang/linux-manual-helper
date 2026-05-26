---
title: night_filter(1) - Linux man page
source: "https://linux.die.net/man/1/night_filter"
---

# night_filter(1) - Linux man page

## Name

night_filter - select filter or print current one

## Synopsis

night_filter [-f filter] [-list]

## Description

The options are as follows:

options:

info print current filter

**-f**
: set filter, one from -list

**-list**
: list of defined filters

**-init**
: (re)initialize filter wheel

**-p**
: show progress indicator

**-host**
: address:port internet address server, default: local connect

## Environment

Setting of environment variable NIGHTVIEW_HOST is equivalent to -host option.

## Reporting Bugs

[http://integral.sci.muni.cz](http://integral.sci.muni.cz/)

## Bugs

Not found except listed on [http://integral.sci.muni.cz](http://integral.sci.muni.cz/).

## See Also

***nightview** (1)* . See the /usr/share/doc/nightview-doc directory for description. Homepage: [http://www.physics.muni.cz/mb/nightview/](http://www.physics.muni.cz/mb/nightview/)

## Author

This manual page was written by F. Hroch <[hroch@physics.muni.cz](mailto:hroch@physics.muni.cz)>, for the Debian GNU/Linux system (but may be used by others).