---
title: "bigloo(1): ' practical Scheme compiler' - Linux man page"
source: "https://linux.die.net/man/1/bigloo"
---

# bigloo(1) - Linux man page

## Name

bigloo v2.3 - 'a practical Scheme compiler'

## Synopsis

**bigloo** [ options ] *[* input ]

## Description

**Bigloo** is a Scheme compiler. Scheme is defined in an IEEE standard for the Scheme Programming Language but Bigloo does not entirely conform to it. The compiler produces either C files or **Java** class files. The C files are then compiled by any **ISO** C compiler to produce *.o* or *executable* files. **Bigloo** is a module compiler which means that it is allowed to compile several files and to link them together to produce an unique executable.

## Options

options
: Many options are available. Type 'bigloo -help' to print them.

-jvm
: Produces Java class files instead of C files. This option has to be used when compiling and when linking.

-no-jvmjar
: Disable jar file production when linking with *-jvm* .

*input*
: If an input file is provided, Bigloo compiles it. Otherwise the interpreter is entered. Input must be a *recognized* Scheme source file name (i.e. a file name with a recognized suffix (see *-suffix* option)).

## Configuration File

Each **Bigloo** 's user can use a special configuration file. This file must be named '~/.bigloorc'. This file makes it possible to modify the behaviour of the compiler. This file is a regular Scheme file which contains expressions bound in an environment where compiler parameters are bound. See the documentation for details.

## Environment Variables

**BIGLOOHEAP**
: Set the environment size (in megabytes). The default value is 4.

**TMPDIR**
: Set the temporary directory. The default value is '/tmp'.

**BIGLOOLIB**
: The path to find the Bigloo's library.

**BIGLOOJAVAOPT**
: Java Virtual Machine options when running Bigloo a application.

## Files

/.../lib/bigloo/2.3a/bigloo.heap -- saved heap image for the compiler.  
/.../lib/bigloo/2.3a/bigloo.jheap -- saved heap image for the compiler for *-jvm* compiations.  
/.../lib/bigloo/2.3a/bigloo.h -- definitions which are #include'd in the C code.  
/.../lib/bigloo/2.3a/libbigloo.a -- library.  
/.../lib/bigloo/2.3a/libbigloo_u.a -- library.  
~/.bigloorc -- user 'runtime-command' configuration file.  
/.../.bigloorc -- idem.

## See Also

***[bglafile](https://linux.die.net/man/1/bglafile)** (1)* , ***[bgljfile](https://linux.die.net/man/1/bgljfile)** (1)* , ***[bgldepend](https://linux.die.net/man/1/bgldepend)** (1)* , ***[bglmake](https://linux.die.net/man/1/bglmake)** (1)* , ***[bglpp](https://linux.die.net/man/1/bglpp)** (1)* , ***[bglprof](https://linux.die.net/man/1/bglprof)** (1)* , ***[bgltags](https://linux.die.net/man/1/bgltags)** (1)* , ***[bglmco](https://linux.die.net/man/1/bglmco)** (1)* , ***[gcc](https://linux.die.net/man/1/gcc)** (1)* , ***camloo** (1)* , ***cigloo** (1)* , ***jigloo** (1)* .

## Author

Manuel SERRANO, [Manuel.Serrano@inria.fr](mailto:Manuel.Serrano@inria.fr)