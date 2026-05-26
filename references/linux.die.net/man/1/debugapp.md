---
title: "debugapp(1): wrapper for openapp - Linux man page"
source: "https://linux.die.net/man/1/debugapp"
---

# debugapp(1) - Linux man page

## Name

debugapp - A wrapper for openapp.

## Synopsis

**debugapp** [ **--find** ] [ **--gdb=...** ] *application* [ *arguments...* ]

## Description

**debugapp** is a tool that helps you start or find applications by name in debugging mode. It acts as a wrapper around **openapp** , and calls openapp with the **--debug** option; we recommend using openapp directly.

By default gdb is used as the debugger, but this can be changed with the **--gdb=** option or through the **GDB** enviroment variable.

The *arguments* are the arguments passed to the application.

See the ***openapp** (1)* man-page for a complete description.

## See Also

***[openapp](https://linux.die.net/man/1/openapp)** (1)*

## History

Work on **debugapp** started in October 1997 by Ovidiu Predescu <[ovidiu@net-community.com](mailto:ovidiu@net-community.com)>. In October 2006 Nicola Pero <[nicola.pero@meta-innovation.com](mailto:nicola.pero@meta-innovation.com)> merged it with openapp.

## Authors

This man page was written by Dennis Leeuw <[dleeuw@made-it.com](mailto:dleeuw@made-it.com)>.

## Referenced By

**[library-combo](https://linux.die.net/man/7/library-combo)** (7), **[opentool](https://linux.die.net/man/1/opentool)** (1)