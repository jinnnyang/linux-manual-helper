---
title: "jcf-dump(1): print info about Java class files - Linux man page"
source: "https://linux.die.net/man/1/jcf-dump"
---

# jcf-dump(1) - Linux man page

## Name

jcf-dump - print information about Java class files

## Synopsis

jcf-dump [ **-c** ] [ **--javap** ] [ **--classpath** = *path* ] [ **--CLASSPATH** = *path* ] [ **-I** *dir* ...] [ **-o** *file* ] [ **--version** ] [ **--help** ] [ **-v** ] [ **--verbose** ] *classname* ...

## Description

This is a class file examiner, similar to "javap". It will print information about a number of classes, which are specified by class name or file name.

## Options

**-c**

Disassemble method bodies. By default method bodies are not printed.
**--print-constants**
: Print the constant pool. When printing a reference to a constant also print its index in the constant pool.

**--javap**
: Generate output in "javap" format. The implementation of this feature is very incomplete.

**--classpath=** *path*
**--CLASSPATH=** *path*
**-I** *directory*
**-o** *file*
: These options as the same as the corresponding **gcj** options.

**--help**
: Print help, then exit.

**--version**
: Print version number, then exit.

**-v, --verbose**
: Print extra information while running. Implies "--print-constants".

## See Also

**[gcc](https://linux.die.net/man/1/gcc)** (1), **[gcj](https://linux.die.net/man/1/gcj)** (1), **[gcjh](https://linux.die.net/man/1/gcjh)** (1), **[gij](https://linux.die.net/man/1/gij)** (1), **jcf-dump** (1), **gfdl** (7), and the Info entries for *gcj* and *gcc* .

## Copyright

Copyright © 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008 Free Software Foundation, Inc.

Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.2 or any later version published by the Free Software Foundation; with no Invariant Sections, the Front-Cover Texts being (a) (see below), and with the Back-Cover Texts being (b) (see below). A copy of the license is included in the man page **gfdl** (7).

(a) The FSF 's Front-Cover Text is:

```
A GNU Manual
```

(b) The FSF 's Back-Cover Text is:

```
You have freedom to copy and modify this GNU Manual, like GNU
software.  Copies published by the Free Software Foundation raise
funds for GNU development.
```

## Referenced By

**[gcj-dbtool](https://linux.die.net/man/1/gcj-dbtool)** (1), **[gjnih](https://linux.die.net/man/1/gjnih)** (1), **[jv-scan](https://linux.die.net/man/1/jv-scan)** (1)