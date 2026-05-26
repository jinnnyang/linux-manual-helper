---
title: "zdump(8): timezone dumper - Linux man page"
source: "https://linux.die.net/man/8/zdump"
---

# zdump(8) - Linux man page

## Name

zdump - timezone dumper

## Synopsis

**zdump** [ **--version** ] [ **--help** ] [ **-v** ] [ **-c** [ *loyear* **,** ] *hiyear* ] [ *zonename* ... ]

## Description

*Zdump* prints the current time in each *zonename* named on the command line.

These options are available:

**--version**
: Output version information and exit.

**--help**
: Output short usage and exit.

**-v**
: For each *zonename* on the command line, print the time at the lowest possible time value, the time one day after the lowest possible time value, the times both one second before and exactly at each detected time discontinuity, the time at one day less than the highest possible time value, and the time at the highest possible time value. Each line ends with **isdst=1** if the given time is Daylight Saving Time or **isdst=0** otherwise.

**-c** *[* loyear **,** ] *hiyear*
: Cut off the verbose output near the start of the given **year** (s). The output still includes the lowest possible time value and one day after it, and the highest possible time value preceded by the time value one day before it.

## See Also

***[tzfile](https://linux.die.net/man/5/tzfile)** (5)* , ***[zic](https://linux.die.net/man/8/zic)** (8)*

## Referenced By

**[tzselect](https://linux.die.net/man/8/tzselect)** (8)