---
title: airrac-config(1) - Linux man page
source: "https://linux.die.net/man/1/airrac-config"
---

# airrac-config(1) - Linux man page

## Name

airrac-config - Configuration Script for the C++ Simulated Revenue Accounting (RAC) System Library

## Synopsis

**airrac-config** [--prefix] [--version] [--libs] [--cflags]

## Description

*airrac-config* is a tool that is used by configure to determine the compiler and linker flags that should be used to compile and link programs that use *AirRAC* . It is also used internally by the .m4 macros, that are included with *AirRAC* , for GNU autoconf.

## Options

*airrac-config* accepts the following options:

**--help**  
Display this help and exit

**--prefix**  
Show the AirRAC installation prefix.

**--version**  
Print the currently installed version of AirRAC on the standard output.

**--libs**  
Print the linker flags that are necessary to link with the AirRAC library.

**--cflags**  
Print the compiler flags that are necessary to compile with the AirRAC library.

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

****[airrac](https://linux.die.net/man/1/airrac)** (1)** , **boost-config** (1), **[airrac-library](https://linux.die.net/man/3/airrac-library)** (3)

## Copyright

Copyright © 2009-2011 Denis Arnaud

See the COPYING file for more information on the (LGPLv2+) license, or directly on Internet:  
[http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html](http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html)