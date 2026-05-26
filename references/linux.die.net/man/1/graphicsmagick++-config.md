---
title: graphicsmagick++-config(1) - Linux man page
source: "https://linux.die.net/man/1/graphicsmagick++-config"
---

# graphicsmagick++-config(1) - Linux man page

## Name

GraphicsMagick++-config - get information about the installed version of Magick++

## Synopsis

**GraphicsMagick++-config [--cppflags] [--cxxflags] [--exec-prefix] [--ldflags] [--libs] [--prefix] [--version]**

## Description

**GraphicsMagick++-config** prints the compiler and linker flags required to compile and link programs that use the **GraphicsMagick** C++ Application Programmer Interface (known as **Magick++** ).

## Examples

To print the version of the installed distribution of **Magick++** , use:

```
GraphicsMagick++-config --version
```

To compile a program that calls the **GraphicsMagick** C++ Application Programmer Interface, use:

```
c++ 'GraphicsMagick++-config --cxxflags --cppflags --ldflags --libs' program.cpp
```

## Options

**--cppflags**

: Print the preprocessor flags that are needed to find the **GraphicsMagick** C and C++ include files and defines to ensures that the GraphicsMagick data structures match between your program and the installed libraries.

**--cxxflags**
: Print the compiler flags that were used to compile **libMagick++** .

**--exec-prefix**
: Print the directory under which target specific binaries and executables are installed.

**--ldflags**
: Print the linker flags that are needed to link with the **libMagick++** library.

**--libs**

Print the linker flags that are needed to link a program with **libMagick++** .
**--prefix**
: Print the directory under which the package is installed.

**--version**
: Print the version of the **GraphicsMagick** distribution to standard output.

## Copyright

Copyright © 2002 GraphicsMagick Group Copyright © 2000 ImageMagick Studio

## Authors

Bob Friesenhahn, ImageMagick Studio