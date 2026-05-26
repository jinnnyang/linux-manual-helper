---
title: x_report(1) - Linux man page
source: "https://linux.die.net/man/1/x_report"
---

# x_report(1) - Linux man page

## Name

**x_report** - Report Cross-Over Error Statistics for Cruises

## Synopsis

**x_report** [ *leg* ] [ **-X** *legbase* ] [ **-G** ] [ **-M** ] [ **-T** ]

## Description

**x_report** reads the x_system data base file and prints out statistics for each leg. The statistics are the number of, means, and standard deviations of COEs for both the internal and external cases. One or more data types (GMT) may be specified.

*leg*
: Report on *leg* only. [Default is all legs].

**-X**
: Specify alternate leg data base [Default is *xx_legs.b* ].

**-G**
: Give information for Gravity cross-overs only. [Default is G, M, and T].

**-M**
: Give information for Magnetics cross-overs only. [Default is G, M, and T].

**-T**
: Give information for Topography cross-overs only. [Default is G, M, and T].

## See Also

***[gmt](https://linux.die.net/man/1/gmt)** (1)* , ***[x_system](https://linux.die.net/man/1/x_system)** (1)*

## References

Wessel, P. XOVER: A Cross-over Error Detector for Track Data, *Computers & Geosciences, 15* , 333-346.