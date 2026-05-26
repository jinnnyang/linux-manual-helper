---
title: "fluid(1): fast light user-interface designer - Linux man page"
source: "https://linux.die.net/man/1/fluid"
---

# fluid(1) - Linux man page

## Name

fluid - the fast light user-interface designer

## Synopsis

fluid [ -c [ -o *code-filename* -h *header-filename* ] ] [ *filename.fl* ]

## Description

*fluid* is an interactive GUI designer for FLTK. When run with no arguments or with a filename, *fluid* will display the GUI hierarchy and any windows defined in the file. Functions, classes, windows, and GUI components can be manipulated as needed.

When used with the *-c* option, *fluid* will create the necessary C++ header and code files in the current directory. You can override the default extensions, filenames, and directories using the *-o* and *-h* options.

## See Also

***[fltk-config](https://linux.die.net/man/1/fltk-config)** (1)* , ***[fltk](https://linux.die.net/man/3/fltk)** (3)*  
FLTK Programming Manual, Chapter 9  
FLTK Web Site, [http://www.fltk.org/](http://www.fltk.org/)

## Authors

Bill Spitzak and others.