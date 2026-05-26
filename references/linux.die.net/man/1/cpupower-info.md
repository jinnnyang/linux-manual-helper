---
title: cpupower-info(1) - Linux man page
source: "https://linux.die.net/man/1/cpupower-info"
---

# cpupower-info(1) - Linux man page

## Name

cpupower-info - Shows processor power related kernel or hardware configurations

## Synopsis

**cpupower info [ -b ] [ -s ] [ -m ]**

## Description

**cpupower info** shows kernel configurations or processor hardware registers affecting processor power saving policies.

Some options are platform wide, some affect single cores. By default values of core zero are displayed only. cpupower --cpu all cpuinfo will show the settings of all cores, see ***[cpupower](https://linux.die.net/man/1/cpupower)** (1)* how to choose specific cores.

## See Also

Options are described in detail in:

***[cpupower](https://linux.die.net/man/1/cpupower)** (1)* , ***[cpupower-set](https://linux.die.net/man/1/cpupower-set)** (1)*