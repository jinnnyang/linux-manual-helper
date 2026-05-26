---
title: trademgen-config(1) - Linux man page
source: "https://linux.die.net/man/1/trademgen-config"
---

# trademgen-config(1) - Linux man page

## Name

trademgen-config - Configuration Script for the C++ Simulated Travel Demand Generation Library

## Synopsis

**trademgen-config** [--prefix] [--version] [--libs] [--cflags]

## Description

*trademgen-config* is a tool that is used by configure to determine the compiler and linker flags that should be used to compile and link programs that use *TraDemGen* . It is also used internally by the .m4 macros, that are included with *TraDemGen* , for GNU autoconf.

## Options

*trademgen-config* accepts the following options:

**--help**  
Display this help and exit

**--prefix**  
Show the TraDemGen installation prefix.

**--version**  
Print the currently installed version of TraDemGen on the standard output.

**--libs**  
Print the linker flags that are necessary to link with the TraDemGen library.

**--cflags**  
Print the compiler flags that are necessary to compile with the TraDemGen library.

**--sampledir**  
Show where the (StdAir CSV) sample files are located.

**--mandir**  
Show where the manual pages are located.

**--infodir**  
Show where the information pages are located.

**--docdir**  
Show the documentation base directory.

**--htmldocpath**  
Show where the HTML documentation is located.

**--refmanpath**  
Show where the PDF documentation is located.

## See Also

****[trademgen](https://linux.die.net/man/1/trademgen)** (1)** , **boost-config** (1), **[trademgen-library](https://linux.die.net/man/3/trademgen-library)** (3)

## Copyright

Copyright © 2009-2013 Denis Arnaud

See the COPYING file for more information on the (LGPLv2+) license, or directly on Internet:  
[http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html](http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html)

## Referenced By

**[pytrademgen](https://linux.die.net/man/1/pytrademgen)** (1), **[trademgen_drawbookingarrivals](https://linux.die.net/man/1/trademgen_drawbookingarrivals)** (1), **[trademgen_extractbookingrequests](https://linux.die.net/man/1/trademgen_extractbookingrequests)** (1), **[trademgen_generatedemand](https://linux.die.net/man/1/trademgen_generatedemand)** (1), **[trademgen_with_db](https://linux.die.net/man/1/trademgen_with_db)** (1)