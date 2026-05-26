---
title: airsched-config(1) - Linux man page
source: "https://linux.die.net/man/1/airsched-config"
---

# airsched-config(1) - Linux man page

## Name

airsched-config - Configuration Script for the C++ Simulated Airline Schedule Manager Library

## Synopsis

**airsched-config** [--prefix] [--version] [--libs] [--cflags]

## Description

*airsched-config* is a tool that is used by configure to determine the compiler and linker flags that should be used to compile and link programs that use *AirSched* . It is also used internally by the .m4 macros, that are included with *AirSched* , for GNU autoconf.

## Options

*airsched-config* accepts the following options:

**--help**  
Display this help and exit

**--prefix**  
Show the AirSched installation prefix.

**--version**  
Print the currently installed version of AirSched on the standard output.

**--libs**  
Print the linker flags that are necessary to link with the AirSched library.

**--cflags**  
Print the compiler flags that are necessary to compile with the AirSched library.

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

****[airsched](https://linux.die.net/man/1/airsched)** (1)** , **[airsched-library](https://linux.die.net/man/3/airsched-library)** (3)

## Copyright

Copyright © 2009-2011 Denis Arnaud

See the COPYING file for more information on the (LGPLv2+) license, or directly on Internet:  
[http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html](http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html)