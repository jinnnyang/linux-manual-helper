---
title: "service(8): run System V init script - Linux man page"
source: "https://linux.die.net/man/8/service"
---

# service(8) - Linux man page

## Name

service - run a System V init script

## Synopsis

**service** *SCRIPT COMMAND* [ *OPTIONS* ]

**service --status-all**

**service --help** | **-h** | **--version**

## Description

**service** runs a System V init script in as predictable environment as possible, removing most environment variables and with current working directory set to **/** .

The *SCRIPT* parameter specifies a System V init script, located in **/etc/init.d/ *SCRIPT*** . The supported values of *COMMAND* depend on the invoked script, **service** passes *COMMAND* and *OPTIONS* it to the init script unmodified. All scripts should support at least the **start** and **stop** commands. As a special case, if *COMMAND* is **--full-restart** , the script is run twice, first with the **stop** command, then with the **start** command.

**service --status-all** runs all init scripts, in alphabetical order, with the **status** command.

## Files

**/etc/init.d**
: The directory containing System V init scripts.

## Environment

**LANG** , **TERM**
: The only environment variables passed to the init scripts.

## See Also

***[chkconfig](https://linux.die.net/man/8/chkconfig)** (8)* , *****[ntsysv](https://linux.die.net/man/8/ntsysv)** (8)***

## Referenced By

**[mpathconf](https://linux.die.net/man/8/mpathconf)** (8), **[spacewalk-service](https://linux.die.net/man/8/spacewalk-service)** (8)