---
title: "night_power(1): control power of camera - Linux man page"
source: "https://linux.die.net/man/1/night_power"
---

# night_power(1) - Linux man page

## Name

night_power - control the power of camera

## Synopsis

night_power {on|off|info} [-host address]

## Description

The options are as follows:

options:

on switch on camera, failed if cammera not connected

off switch off camera

info print short info about camera

login login into server (test of connection)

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