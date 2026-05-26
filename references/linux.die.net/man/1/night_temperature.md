---
title: "night_temperature(1): camera temperature - Linux man page"
source: "https://linux.die.net/man/1/night_temperature"
---

# night_temperature(1) - Linux man page

## Name

night_temperature - a camera temperature

## Synopsis

night_temperature [get|set] [-t temperature] [-off] [-host address]

## Description

The options are as follows:

options

get:

**-t**
: print ccd current temperature in degrees of Celsius

**-ta**
: print air current temperature in degrees of Celsius

**-ts**
: print temperature setpoint in degrees of Celsius

**-r**
: print current cooling power (relatively, in percents)

**-f**
: print current status of fan, on or off

without switches print all available cooling information

set:

**-t**
: temperature set temperature of a cooler

**-off**
: set regulation of temperature to off

**-host**
: address:port internet address server, local connect is default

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