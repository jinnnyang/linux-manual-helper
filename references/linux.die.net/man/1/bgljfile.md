---
title: "bgljfile(1): Jvm Access File Generator - Linux man page"
source: "https://linux.die.net/man/1/bgljfile"
---

# bgljfile(1) - Linux man page

## Name

Bgljfile - a Jvm Access File Generator

## Synopsis

**bgljfile** [ options ] *file* ...

## Description

**Bgljfile** is a Jvm Access File generator. It produces file that suits Bigloo option *-bgljfile* . A Jvm Access File is a scheme list. Each elements of that list is a list of at least two elements: a module name, the Java class file that implements that module.

## Options

**file**
: Is an file implementing a module. **Bgljfile** reads that file to discover the name of the implemented module.

**-base**
: Set the Jvm base package.

**-o <file>**
: Print Module Access File into *file* . The default is to print the list on the standard output device.

**-suffix <suf>**
: Adds *suf* to the **bgljfile** source file suffixes list. Default suffixes are "scm", "sch" and "bgl".

## Example

If the three files exists and contain legal Bigloo module clause, then:

$ bgljfile foo.scm bar.scm gee.scm

could print out a list like:

(

(foo "./foo")

(bar "./bar")

(gee "./gee")

)

## See Also

***[bigloo](https://linux.die.net/man/1/bigloo)** (1)* , ***[bgldepend](https://linux.die.net/man/1/bgldepend)** (1)* , ***[bglmake](https://linux.die.net/man/1/bglmake)** (1)* , ***[bglpp](https://linux.die.net/man/1/bglpp)** (1)* , ***[bglprof](https://linux.die.net/man/1/bglprof)** (1)* , ***[bgltags](https://linux.die.net/man/1/bgltags)** (1)*

## Author

Manuel SERRANO, [Manuel.Serrano@inria.fr](mailto:Manuel.Serrano@inria.fr)