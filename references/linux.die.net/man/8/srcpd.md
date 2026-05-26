---
title: "srcpd(8): SRCP speaking daemon - Linux man page"
source: "https://linux.die.net/man/8/srcpd"
---

# srcpd(8) - Linux man page

## Name

srcpd - SRCP speaking daemon

## Synopsis

**srcpd** [ options ]

## Description

This is not a complete manual. You have to consult the project home page at [http://srcpd.sourceforge.net](http://srcpd.sourceforge.net/) for full documentation!

**srcpd** is a unix daemon speaking the simple railroad command protocol SRCP.

Upon startup it reads in a configuration file named srcpd.conf from the usual places. The SRCP itself is specified on [http://srcpd.sourceforge.net/srcp](http://srcpd.sourceforge.net/srcp).

## Options

**-h**
: prints some useful help about command line options and exit

**-v**
: print program version, SRCP Level and exit

**-f** *<filename>*
: use the specified filename as the configuration file. The default value will be defined at compile time and can be displayd using the -h parameter.

## See Also

***[http://srcpd.sourceforge.net/srcpd](http://srcpd.sourceforge.net/srcpd)***

## Bugs

There ARE bugs, we're sure.

## Authros

the srcpd team on sourceforge

## License

General Public License, Version2