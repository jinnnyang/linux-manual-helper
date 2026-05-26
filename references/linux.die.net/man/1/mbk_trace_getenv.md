---
title: mbk_trace_getenv(1) - Linux man page
source: "https://linux.die.net/man/1/mbk_trace_getenv"
---

# mbk_trace_getenv(1) - Linux man page

## Name

**MBK_TRACE_GETENV** - defines getenv() debug output

## Synopsis

Bourne Shell : **MBK_TRACE_GETENV** = *yes* ; export MBK_TRACE_GETENV

C-shell : sentenv ***MBK_TRACE_GETENV*** *yes*

## Description

If **MBK_TRACE_GETENV** is set to "yes", all alliance tools will print debug info to stdout each time a getenv() syscall is done.

## Output Example

***--- mbk --- mbkgetenv VH_PATSFX : pat***

## See Also

****[mbk](https://linux.die.net/man/3/mbk)** (3) **[mbkgetenv](https://linux.die.net/man/3/mbkgetenv)** (3).**