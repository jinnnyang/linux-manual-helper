---
title: rasqal-config(1) - Linux man page
source: "https://linux.die.net/man/1/rasqal-config"
---

# rasqal-config(1) - Linux man page

## Name

rasqal-config - script to get information about the installed version of the RDF query library

## Synopsis

**rasqal-config** [--prefix *[=DIR]* ] [--libs] [--libtool-libs] [--cflags] [--version] [--version-decimal] [--help]

## Description

*rasqal-config* is a tool that is used to determine the compile and linker flags that should be used to compile and link programs that use the Rasqal RDF query library.

## Options

*rasqal-config* accepts the following options:

**--version**
: Print the currently installed version of rasqal on the standard output.

**--version-decimal**
: Print the currently installed version of rasqal as a decimal integer.

**--libs**

Print the linker flags that are necessary to link a program with Rasqal.
**--libtool-libs**
: Print the path to the libtool file for rasqal.

**--cflags**
: Print the compiler flags that are necessary to compile a program with the RDF query language.

**--prefix=PREFIX**
: If specified, use PREFIX instead of the installation prefix that Rasqal was built with when computing the output for the --cflags and --libs options. This option must be specified before any --libs or --cflags options.

## See Also

****[librasqal](https://linux.die.net/man/3/librasqal)** (3)**

## Author

Dave Beckett - [http://purl.org/net/dajobe/](http://purl.org/net/dajobe/)

## Referenced By

**[roqet](https://linux.die.net/man/1/roqet)** (1)