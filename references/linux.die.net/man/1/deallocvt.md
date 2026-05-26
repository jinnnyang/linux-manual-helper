---
title: deallocvt(1) - Linux man page
source: "https://linux.die.net/man/1/deallocvt"
---

# deallocvt(1) - Linux man page

## Name

deallocvt - deallocate unused virtual consoles

## Synopsis

**deallocvt** [ *N* ...]

## Description

The command **deallocvt** deallocates kernel memory and data structures for all unused virtual consoles. If one or more arguments *N* ... are given, only the corresponding consoles */dev/ttyN* are deallocated.

A virtual console is unused if it is not the foreground console, and no process has it open for reading or writing, and no text has been selected on its screen.

## See Also

***[chvt](https://linux.die.net/man/1/chvt)** (1)* , ***[openvt](https://linux.die.net/man/1/openvt)** (1)*

## Referenced By

**[console](https://linux.die.net/man/4/console)** (4)