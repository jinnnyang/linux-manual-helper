---
title: cherokee-config(1) - Linux man page
source: "https://linux.die.net/man/1/cherokee-config"
---

# cherokee-config(1) - Linux man page

## Name

cherokee-config - script to get information about the installed version of Cherokee

## Synopsis

**cherokee-config** [--prefix *=<DIR>* ] [--libs] [--cflags] [--version] [--help]

## Description

*cherokee-config* is a tool that is used to determine the compile and linker flags that should be used to compile and link programs that use *Cherokee* .

## Options

*cherokee-config* accepts the following options:

**--version**
: Print the currently installed version of *CHEROKEE* on the standard output.

**--libs**
: Print the linker flags that are necessary to link a *CHEROKEE* program.

**--cflags**
: Print the compiler flags that are necessary to compile a *CHEROKEE* program

**--prefix=PREFIX**
: If specified, use PREFIX instead of the installation prefix that *CHEROKEE* was built with when computing the output for the --cflags and --libs options. This option must be specified before any --libs or --cflags options.

## Author

This manual page was written by Fredrik Hallenberg <[hallon@lysator.liu.se](mailto:hallon@lysator.liu.se)>, for the Debian GNU/linux system (but may be used by others).

## See Also

***[cherokee-admin](https://linux.die.net/man/1/cherokee-admin)** (1)*

This program is a part of the Cherokee web server, ***[cherokee](https://linux.die.net/man/1/cherokee)** (1)*