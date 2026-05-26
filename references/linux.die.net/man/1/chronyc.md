---
title: "chronyc(1): interface for chronyd - Linux man page"
source: "https://linux.die.net/man/1/chronyc"
---

# chronyc(1) - Linux man page

## Name

chronyc - command-line interface for chronyd

## Synopsis

**chronyc** [ *OPTIONS* ]

## Description

*chrony* is a pair of programs for maintaining the accuracy of computer clocks.

**chronyc** is a command-line interface program which can be used to monitor *chronyd* 's performance and to change various operating parateters whilst it is running.

## Usage

A detailed description of all commands supported by **chronyc** is available via the documentation supplied with the distribution ( *chrony.txt* and *chrony.texi* ).

## Options

A summary of the options supported by **chronyc** is included below.

**-h** *hostname*
: specify hostname

**-p** *port-number*
: specify port-number

**-n**
: display raw IP addresses (don't attempt to look up hostnames)

**-4**
: resolve hostnames only to IPv4 addresses

**-6**
: resolve hostnames only to IPv6 addresses

**-m**
: allow multiple commands to be specified on the command line. Each argument will be interpreted as a whole command.

*command*
: specify command. If no command is given, chronyc will read commands interactively.

## Version

1.25

## Bugs

To report bugs, please visit [http://chrony.tuxfamily.org](http://chrony.tuxfamily.org/)

## See Also

*****[chronyd](https://linux.die.net/man/8/chronyd)** (8)*** **,** *****[chrony](https://linux.die.net/man/1/chrony)** (1)***

[http://chrony.tuxfamily.org/](http://chrony.tuxfamily.org/)

## Author

Richard Curnow <[rc@rc0.org.uk](mailto:rc@rc0.org.uk)>

This man-page was written by Jan Schaumann <[jschauma@netmeister.org](mailto:jschauma@netmeister.org)> as part of "The Missing Man Pages Project". Please see [http://www.netmeister.org/misc/m2p2/index.html](http://www.netmeister.org/misc/m2p2/index.html) for details.

The complete chrony documentation is supplied in texinfo format.

## Referenced By

**[chrony.conf](https://linux.die.net/man/5/chrony.conf)** (5)