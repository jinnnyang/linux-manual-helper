---
title: simfqt-config(1) - Linux man page
source: "https://linux.die.net/man/1/simfqt-config"
---

# simfqt-config(1) - Linux man page

## Name

simfqt-config - Configuration Script for the C++ Simulated Fare Quote System Library

## Synopsis

**simfqt-config** [--prefix] [--version] [--libs] [--cflags]

## Description

*simfqt-config* is a tool that is used by configure to determine the compiler and linker flags that should be used to compile and link programs that use *SimFQT* . It is also used internally by the .m4 macros, that are included with *SimFQT* , for GNU autoconf.

## Options

*simfqt-config* accepts the following options:

**--help**  
Display this help and exit

**--prefix**  
Show the SimFQT installation prefix.

**--version**  
Print the currently installed version of SimFQT on the standard output.

**--libs**  
Print the linker flags that are necessary to link with the SimFQT library.

**--cflags**  
Print the compiler flags that are necessary to compile with the SimFQT library.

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

****[simfqt](https://linux.die.net/man/1/simfqt)** (1)** , **simfqt-parseFareRules** (1), **[simfqt-library](https://linux.die.net/man/3/simfqt-library)** (3)

## Copyright

Copyright © 2009-2011 Denis Arnaud

See the COPYING file for more information on the (LGPLv2+) license, or directly on Internet:  
[http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html](http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html)

## Referenced By

**[simfqt_parsefarerules](https://linux.die.net/man/1/simfqt_parsefarerules)** (1)