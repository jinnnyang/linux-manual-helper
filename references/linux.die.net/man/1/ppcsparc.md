---
title: ppcsparc(1) - Linux man page
source: "https://linux.die.net/man/1/ppcsparc"
---

# ppcsparc(1) - Linux man page

## Name

ppcsparc - Free Pascal Compiler (FPC) binary, name derived from Portable

Pascal Compiler

## Synopsis

**ppcsparc [options] [sourcefile]**

## Description

This binary is the back-end binary of the *Free* Pascal Compiler (FPC) which is a *Turbo* Pascal and *Delphi* (7.0) compatible standalone (non GCC frontend) multitarget Pascal compiler.

This binary should not be called directly, instead the **fpc** program should be used instead. It will choose the right back-end for compiling units for the requested platforms.

## Options

For a complete list of all supported command-line options, see the ***[fpc](https://linux.die.net/man/1/fpc)** (1)* manual page.

## See Also

***[fpc](https://linux.die.net/man/1/fpc)** (1)*