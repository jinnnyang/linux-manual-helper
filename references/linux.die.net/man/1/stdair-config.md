---
title: stdair-config(1) - Linux man page
source: "https://linux.die.net/man/1/stdair-config"
---

# stdair-config(1) - Linux man page

## Name

stdair-config - Configuration Script for the C++ Standard Airline IT Object Library

## Synopsis

**stdair-config** [--prefix] [--version] [--libs] [--cflags]

## Description

*stdair-config* is a tool that is used by configure to determine the compiler and linker flags that should be used to compile and link programs that use *StdAir* . It is also used internally by the .m4 macros, that are included with *StdAir* , for GNU autoconf.

## Options

*stdair-config* accepts the following options:

**--help**  
Display this help and exit

**--prefix**  
Show the StdAir installation prefix.

**--version**  
Print the currently installed version of StdAir on the standard output.

**--libs**  
Print the linker flags that are necessary to link with the StdAir library.

**--cflags**  
Print the compiler flags that are necessary to compile with the StdAir library.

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

****[stdair](https://linux.die.net/man/1/stdair)** (1)** , **boost-config** (1), **[stdair-library](https://linux.die.net/man/3/stdair-library)** (3)

## Copyright

Copyright © 2009-2011 Denis Arnaud

See the COPYING file for more information on the (LGPLv2+) license, or directly on Internet:  
[http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html](http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html)