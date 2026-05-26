---
title: soci-config(1) - Linux man page
source: "https://linux.die.net/man/1/soci-config"
---

# soci-config(1) - Linux man page

## Name

soci-config - script to get version number and compiler flags of the installed SOCI library

## Synopsis

**soci-config** [--prefix] [--version] [--libs] [--cflags]

## Description

*soci-config* is a tool that is used to configure to determine the compiler and linker flags that should be used to compile and link programs that use *SOCI* . It is also used internally to the .m4 macros for GNU autoconf that are included with *SOCI* .

## Options

*soci-config* accepts the following options:

**--version**
: Print the currently installed version of *SOCI* on the standard output.

**--libs**

Print the linker flags that are necessary to link a *SOCI* program, with cblas
**--cflags**
: Print the compiler flags that are necessary to compile a *SOCI* program.

**--prefix**
: Show the SOCI installation prefix.

## See Also

**[gtk-config](https://linux.die.net/man/1/gtk-config)** (1), **gnome-config** (1)

## Copyright

Copyright © 2009 Denis Arnaud

Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation.