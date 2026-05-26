---
title: "usleep(1): sleep some number of microseconds - Linux man page"
source: "https://linux.die.net/man/1/usleep"
---

# usleep(1) - Linux man page

## Name

usleep - sleep some number of microseconds

## Synopsis

**usleep** [ *number* ]

## Description

**usleep** sleeps some number of microseconds. The default is 1.

## Options

*--usage* Show short usage message.

*--help, -?*
: Print help information.

*-v, --version*
: Print version information.

## Bugs

Probably not accurate on many machines down to the microsecond. Count on precision only to -4 or maybe -5.

## Author

Donald Barnes <[djb@redhat.com](mailto:djb@redhat.com)>  
Erik Troan <[ewt@redhat.com](mailto:ewt@redhat.com)>