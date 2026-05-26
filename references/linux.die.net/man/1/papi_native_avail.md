---
title: papi_native_avail(1) - Linux man page
source: "https://linux.die.net/man/1/papi_native_avail"
---

# papi_native_avail(1) - Linux man page

## Name

papi_native_avail - provides detailed information for PAPI native events.

## Synopsis

**papi_native_avail**

## Description

**papi_native_avail** is a PAPI utility program that reports information about the native events available on the current platform. A native event is an event specific to a specific hardware platform. On many platforms, a specific native event may have a number of optional settings. In such cases, the native event and the valid settings are presented, rather than every possible combination of those settings. For each native event, a name, a description, and specific bit patterns are provided.

## Options

This utility has no command line options.

## Bugs

There are no known bugs in this utility.

If you find a bug, it should be reported to the PAPI Mailing List at <[ptools-perfapi@ptools.org](mailto:ptools-perfapi@ptools.org)>.

## See Also

***[papi](https://linux.die.net/man/3/papi)** (3)* , ***[papi_avail](https://linux.die.net/man/1/papi_avail)** (1)* , ***[papi_clockres](https://linux.die.net/man/1/papi_clockres)** (1)* , ***[papi_command_line](https://linux.die.net/man/1/papi_command_line)** (1)* , ***[papi_cost](https://linux.die.net/man/1/papi_cost)** (1)* , ***[papi_decode](https://linux.die.net/man/1/papi_decode)** (1)* , ***[papi_event_chooser](https://linux.die.net/man/1/papi_event_chooser)** (1)* , ***[papi_mem_info](https://linux.die.net/man/1/papi_mem_info)** (1)*