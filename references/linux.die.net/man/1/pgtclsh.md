---
title: "pgtclsh(1): PostgreSQL Tcl shell client - Linux man page"
source: "https://linux.die.net/man/1/pgtclsh"
---

# pgtclsh(1) - Linux man page

## Name

pgtclsh - PostgreSQL Tcl shell client

## Synopsis

**pgtclsh** [ *filename* **[** *argument...* **]** ]

## Description

**pgtclsh** is a **Tcl** shell interface extended with PostgreSQL database access functions. (Essentially, it is **tclsh** with *libpgtcl* loaded.) Like with the regular **Tcl** shell, the first command line argument is a script file, any remaining arguments are passed to the script. If no script file is named, the shell is interactive.

A **Tcl** shell with **Tk** and PostgreSQL functions is available as **pgtksh** (1).

## See Also

**pgtksh** (1), [XRef to PGTCL] (description of *libpgtcl* ) , **[tclsh](https://linux.die.net/man/1/tclsh)** (1)