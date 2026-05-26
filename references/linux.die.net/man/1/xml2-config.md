---
title: xml2-config(1) - Linux man page
source: "https://linux.die.net/man/1/xml2-config"
---

# xml2-config(1) - Linux man page

## Name

xml-config - script to get information about the installed version of GNOME-XML

## Synopsis

**xml-config** [--prefix *[=DIR]* ] [--libs] [--cflags] [--version] [--help]

## Description

*xml-config* is a tool that is used to determine the compile and linker flags that should be used to compile and link programs that use *GNOME-XML* .

## Options

*xml-config* accepts the following options:

**--version**
: Print the currently installed version of *GNOME-XML* on the standard output.

**--libs**

Print the linker flags that are necessary to link a *GNOME-XML* program.
**--cflags**
: Print the compiler flags that are necessary to compile a *GNOME-XML* program.

**--prefix=PREFIX**
: If specified, use PREFIX instead of the installation prefix that *GNOME-XML* was built with when computing the output for the --cflags and --libs options. This option must be specified before any --libs or --cflags options.

## Author

This manual page was written by Fredrik Hallenberg <[hallon@lysator.liu.se](mailto:hallon@lysator.liu.se)>, for the Debian GNU/linux system (but may be used by others).