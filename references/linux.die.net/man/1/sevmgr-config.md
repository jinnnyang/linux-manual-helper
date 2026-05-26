---
title: sevmgr-config(1) - Linux man page
source: "https://linux.die.net/man/1/sevmgr-config"
---

# sevmgr-config(1) - Linux man page

## Name

sevmgr-config - Configuration Script for the C++ Simulation-Oriented Discrete Event Management Library

## Synopsis

**sevmgr-config** [--prefix] [--version] [--libs] [--cflags]

## Description

*sevmgr-config* is a tool that is used by configure to determine the compiler and linker flags that should be used to compile and link programs that use *SEvMgr* . It is also used internally by the .m4 macros, that are included with *SEvMgr* , for GNU autoconf.

## Options

*sevmgr-config* accepts the following options:

**--help**  
Display this help and exit

**--prefix**  
Show the SEvMgr installation prefix.

**--version**  
Print the currently installed version of SEvMgr on the standard output.

**--libs**  
Print the linker flags that are necessary to link with the SEvMgr library.

**--cflags**  
Print the compiler flags that are necessary to compile with the SEvMgr library.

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

****[sevmgr](https://linux.die.net/man/1/sevmgr)** (1)** , ****[sevmgr_demo](https://linux.die.net/man/1/sevmgr_demo)** (1)** , **[sevmgr-library](https://linux.die.net/man/3/sevmgr-library)** (3)

## Copyright

Copyright © 2009-2012 Denis Arnaud

See the COPYING file for more information on the (LGPLv2+) license, or directly on Internet:  
[http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html](http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html)