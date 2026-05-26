---
title: "lneato(1): Customizable Graph Editor - Linux man page"
source: "https://linux.die.net/man/1/lneato"
---

# lneato(1) - Linux man page

## Name

lneato - A Customizable Graph Editor

## Synopsis

**lneato** [ **-V** ] [ *file* ]

## Description

**lneato** is a graph editor for the X Window System. It may be run as a standalone editor, or as a front end for applications that use graphs. It can control multiple windows viewing different graphs.

**lneato** is written on top of **neato** and **lefty** . **lefty** is a general-purpose programmable editor for technical pictures. It has an interpretive programming language similar to AWK and C. The user interface and graph editing operations of **lneato** are written as **lefty** functions. Programmer-defined graph operations may be loaded as well. Graph layouts are made by **neato** , which runs as a separate process that communicates with **lefty** through pipes.

## Usage

The file name is optional. If present, the graph contained in that file is displayed in the **lneato** window.

## Options

**-V**
: Prints the version.

## See Also

***[neato](https://linux.die.net/man/1/neato)** (1)* , ***[lefty](https://linux.die.net/man/1/lefty)** (1)* , ***[dotty](https://linux.die.net/man/1/dotty)** (1)* ,  
*dotty* user guide.