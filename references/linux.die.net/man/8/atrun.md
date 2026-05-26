---
title: "atrun(8): run jobs queued for later execution - Linux man page"
source: "https://linux.die.net/man/8/atrun"
---

# atrun(8) - Linux man page

## Name

atrun - run jobs queued for later execution

## Synopsis

**atrun** [ **-l** *load_avg* ] [ **-d** ]

## Description

**atrun** runs jobs queued by ****[at](https://linux.die.net/man/1/at)** (1)** . It is a shell script invoking **/usr/sbin/atd** with the *-s* option, and is provided for backward compatibility with older installations.

## See Also

**[at](https://linux.die.net/man/1/at)** (1), **[atd](https://linux.die.net/man/8/atd)** (8).

## Author

At was mostly written by Thomas Koenig, [ig25@rz.uni-karlsruhe.de](mailto:ig25@rz.uni-karlsruhe.de).