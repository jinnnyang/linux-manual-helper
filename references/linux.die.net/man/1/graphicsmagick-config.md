---
title: graphicsmagick-config(1) - Linux man page
source: "https://linux.die.net/man/1/graphicsmagick-config"
---

# graphicsmagick-config(1) - Linux man page

## Name

GraphicsMagick-config - get information about the installed version of GraphicsMagick

## Synopsis

**GraphicsMagick-config [--cflags] [--cppflags] [--exec-prefix] [--ldflags] [--libs] [--prefix] [--version]**

## Description

**GraphicsMagick-config** prints the compiler and linker flags required to compile and link programs that use the **GraphicsMagick** Application Programmer Interface.

## Examples

To print the version of the installed distribution of **GraphicsMagick** , use:

```
GraphicsMagick-config --version
```

To compile a program that calls the **GraphicsMagick** Application Programmer Interface, use:

```
cc 'GraphicsMagick-config --cflags --cppflags --ldflags --libs' program.c
```

## Options

**--cflags**

: Print the compiler flags that were used to compile **libMagick** .

**--cppflags**
: Print the preprocessor flags that are needed to find the **GraphicsMagick** C include files and defines to ensure that the GraphicsMagick data structures match between your program and the installed libraries.

**--exec-prefix**
: Print the directory under which target specific binaries and executables are installed.

**--ldflags**
: Print the linker flags that are needed to link with the **GraphicsMagick** library.

**--libs**

Print the linker flags that are needed to link a program with **libGraphicsMagick** .
**--version**
: Print the version of the **GraphicsMagick** distribution to standard output.

## Copyright

Copyright © 2002 GraphicsMagick Group

Copyright © 2002 ImageMagick Studio

## Authors

Bob Friesenhahn