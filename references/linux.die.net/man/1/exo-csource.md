---
title: exo-csource(1) - Linux man page
source: "https://linux.die.net/man/1/exo-csource"
---

# exo-csource(1) - Linux man page

## Name

exo-csource - C code generation utility for arbitrary data

## Synopsis

**exo-csource** [options] [file]

**exo-csource** [options] --build-list [[name] [file]...]

## Description

**exo-csource** is a small utility that generates C code containing arbitrary data, useful for compiling texts or other data directly into programs.

## Invocation

**exo-csource** either takes as input one file name to generate code for, or, using the **--build-list** option, a list of ( *name* , *file* ) pairs to generate code for a list of images into named variables.

**Options**

**-h** , **--help**
: Print brief help and exit.

**-v** , **--version**
: Print version information and exit.

**--extern**
: Generate extern symbols.

**--static**
: Generate static symbols (default).

**--name=identifier**
: Specifies the *identifier* name (prefix) for the generated variables (only used if **--build-list** was not specified as well).

**--build-list**
: Enables ( *name* , *file* ) pair parsing mode.

## See Also

The **gdk-pixbuf-csource** utility which ships with the Gtk+ distribution, available from **www.gtk.org** [1] .

## Author

**exo-csource** was written by Benedikt Meurer [benny@xfce.org](mailto:benny@xfce.org).

This manual page was provided by Benedikt Meurer [benny@xfce.org](mailto:benny@xfce.org).

## Notes

1.

www.gtk.org
: [http://www.gtk.org](http://www.gtk.org/)