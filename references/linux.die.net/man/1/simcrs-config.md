---
title: simcrs-config(1) - Linux man page
source: "https://linux.die.net/man/1/simcrs-config"
---

# simcrs-config(1) - Linux man page

## Name

simcrs-config - Configuration Script for the C++ Simulated Travel-Oriented Distribution System Library

## Synopsis

**simcrs-config** [--prefix] [--version] [--libs] [--cflags]

## Description

*simcrs-config* is a tool that is used by configure to determine the compiler and linker flags that should be used to compile and link programs that use *SimCRS* . It is also used internally by the .m4 macros, that are included with *SimCRS* , for GNU autoconf.

## Options

*simcrs-config* accepts the following options:

**--version**  
Print the currently installed version of SimCRS on the standard output.

**--sampledir**  
Show where the (CSV) sample files are located.

**--libs**  
Print the linker flags that are necessary to link with the SimCRS library.

**--cflags**  
Print the compiler flags that are necessary to compile with the SimCRS library.

**--prefix**  
Show the SimCRS installation prefix.

## See Also

****[simcrs](https://linux.die.net/man/1/simcrs)** (1)** , **simcrs-config** (1), **boost-config** (1)

## Copyright

Copyright © 2009-2011 Denis Arnaud

See the COPYING file for more information on the (LGPLv2+) license, or directly on Internet:  
[http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html](http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html)

## Referenced By

**[simcrs-library](https://linux.die.net/man/3/simcrs-library)** (3)