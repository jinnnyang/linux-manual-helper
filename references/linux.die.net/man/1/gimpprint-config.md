---
title: gimpprint-config(1) - Linux man page
source: "https://linux.die.net/man/1/gimpprint-config"
---

# gimpprint-config(1) - Linux man page

## Name

gimpprint-config - script to get information about the installed version of gimpprint

## Synopsis

**gimpprint-config** [--prefix *[=DIR]* ] [--exec-prefix *[=DIR]* ] [--version] [--libs] [--cflags]

## Description

*gimpprint-config* is a tool that is used to determine the compiler and linker flags that should be used to compile and link programs that use *Gimp-Print* . It is also used internally to the .m4 macros for GNU autoconf that are included with *Gimp-Print* .

## Options

*gimpprint-config* accepts the following options:

**--version**
: Print the currently installed version of *Gimp-Print* on the standard output.

**--libs**

Print the linker flags that are necessary to link a *Gimp-Print* program.
**--cflags**
: Print the compiler flags that are necessary to compile a *Gimp-Print* program.

**--prefix=PREFIX**
: If specified, use PREFIX instead of the installation prefix that *Gimp-Print* was built with when computing the output for the --cflags and --libs options. This option is also used for the exec prefix if --exec-prefix was not specified. This option must be specified before any --libs or --cflags options.

**--exec-prefix=PREFIX**
: If specified, use PREFIX instead of the installation exec prefix that *Gimp-Print* was built with when computing the output for the --cflags and --libs options. This option must be specified before any --libs or --cflags options.

## Copyright

Copyright © 2001 Roger Leigh

This manual page is based on the **[gtk-config](https://linux.die.net/man/1/gtk-config)** (1) manual page by Owen Taylor.

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.

## See Also

**[autoconf](https://linux.die.net/man/1/autoconf)** (1), **[gtk-config](https://linux.die.net/man/1/gtk-config)** (1),