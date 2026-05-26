---
title: "perftest(1): ARC1 service performance tester - Linux man page"
source: "https://linux.die.net/man/1/perftest"
---

# perftest(1) - Linux man page

## Name

perftest - ARC1 service performance tester

## Description

With the

**perftest** command we can test an ARC1 service performance

## Synopsis

**perftest [-c config] [-d debug] host port threads duration**

## Options

**-c config**
: The file containing client chain XML configuration with soap entry point and HOSTNAME, PORTNUMBER and PATH keyword for hostname, port and HTTP path of 'echo' service

**-d debug**
: The textual representation of desired debug level. Available levels: DEBUG, VERBOSE, INFO, WARNING, ERROR, FATAL

**host**
: The name of the host of the service

**port**
: The port to use on the host

**threads**
: The number of concurrent requests

**duration**
: The duration of the test in seconds

## Reporting Bugs

Report

bugs to [http://bugzilla.nordugrid.org](http://bugzilla.nordugrid.org/)

## Copyright

APACHE LICENSE Version 2.0

## Author

Markus Norden <[Markus.Norden@tsl.uu.se](mailto:Markus.Norden@tsl.uu.se)>