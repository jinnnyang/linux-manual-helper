---
title: kpsestat(1) - Linux man page
source: "https://linux.die.net/man/1/kpsestat"
---

# kpsestat(1) - Linux man page

## Name

kpsestat - compute octal mode from mode of existing file

## Synopsis

**kpsestat** *mode file*

## Description

**kpsestat** prints the octal permission of *file* modified according to *mode* on standard output. The *mode* parameter accepts a subset of the symbolic permissions accepted by **[chmod](https://linux.die.net/man/1/chmod)** (1). Use *=* as the mode to obtain the unchanged permissions.

## Options

**kpsestat** accepts the following additional options:

**--help**

Print help message and exit.
**--version**
: Print version information and exit.

## See Also

**[chmod](https://linux.die.net/man/1/chmod)** (1).