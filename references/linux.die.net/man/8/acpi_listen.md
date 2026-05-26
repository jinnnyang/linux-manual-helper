---
title: "acpi_listen(8): ACPI event listener - Linux man page"
source: "https://linux.die.net/man/8/acpi_listen"
---

# acpi_listen(8) - Linux man page

## Name

acpi_listen - ACPI event listener

## Synopsis

**acpi_listen** [ *options* ]

## Description

**acpid** is the system-wide ACPI event catcher. **acpi_listen** is a simple shell-friendly tool which connects to acpid and listens for events. When an event occurs, acpi_listen will print it on stdout.

## Options

**-c** , **--count** *events*

: Receive up to a maximum number of ACPI events, then exit.

**-s** , **--socketfile** *filename*
: This option changes the name of the UNIX domain socket which **acpid** opens. Default is */var/run/acpid.socket* .

**-t** , **--time** *seconds*
: Listen for the specified time in seconds, before exiting.

**-v** , **--version**
: Print version information and exit.

**-h** , **--help**
: Show help and exit.

## Files

**/var/run/acpid.socket**

## Bugs

There are no known bugs. To file bug reports, see **AUTHORS** below.

## See Also

**[regcomp](https://linux.die.net/man/3/regcomp)** (3), **[sh](https://linux.die.net/man/1/sh)** (1), **[socket](https://linux.die.net/man/2/socket)** (2), **[connect](https://linux.die.net/man/2/connect)** (2)

## Authors

Tim Hockin <[thockin@hockin.org](mailto:thockin@hockin.org)>  
Luca Capello <[luca@pca.it](mailto:luca@pca.it)>