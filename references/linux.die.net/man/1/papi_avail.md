---
title: papi_avail(1) - Linux man page
source: "https://linux.die.net/man/1/papi_avail"
---

# papi_avail(1) - Linux man page

## Name

papi_avail - provides availability and detail information for PAPI preset events.

## Synopsis

**papi_avail** [ *-adht* ] [ *-e event* ]

## Description

**papi_avail** is a PAPI utility program that reports information about the current PAPI installation and supported preset events. Using the -e option, it will also display information about specific native events.

## Options

*-a*
: Display only the available PAPI preset events.

*-d*
: Display PAPI preset event information in a more detailed format.

*-h*
: Display help information about this utility.

*-t*
: Display the PAPI preset event information in a tabular format. This is the default.

*-e <event>*
: Display detailed event information for the named event. This event can be either a preset or a native event.

## Bugs

There are no known bugs in this utility.

If you find a bug, it should be reported to the PAPI Mailing List at <[ptools-perfapi@ptools.org](mailto:ptools-perfapi@ptools.org)>.

## See Also

***[papi](https://linux.die.net/man/3/papi)** (3)* , ***[papi_clockres](https://linux.die.net/man/1/papi_clockres)** (1)* , ***[papi_command_line](https://linux.die.net/man/1/papi_command_line)** (1)* , ***[papi_cost](https://linux.die.net/man/1/papi_cost)** (1)* , ***[papi_decode](https://linux.die.net/man/1/papi_decode)** (1)* , ***[papi_event_chooser](https://linux.die.net/man/1/papi_event_chooser)** (1)* , ***[papi_mem_info](https://linux.die.net/man/1/papi_mem_info)** (1)* , ***[papi_native_avail](https://linux.die.net/man/1/papi_native_avail)** (1)*