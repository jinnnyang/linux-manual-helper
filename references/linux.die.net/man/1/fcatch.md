---
title: fcatch(1) - Linux man page
source: "https://linux.die.net/man/1/fcatch"
---

# fcatch(1) - Linux man page

## Name

fcatch - Runs the frysk application crash and signal stack tracing utility

## Synopsis

**fcatch [OPTIONS] -- PATH ARGS**

## Description

**fcatch** Runs the frysk application crash stack tracing utility

fcatch is a small utility that uses the frysk engine to generate stack backtraces from an application crash, or upon receiving a variety of signals.

## Example

fcatch /usr/bin/foo

fcatch -p [PID]

## See Also

**[funit](https://linux.die.net/man/8/funit)** (8) **[fcore](https://linux.die.net/man/1/fcore)** (1) **[fhpd](https://linux.die.net/man/1/fhpd)** (1) **[fstack](https://linux.die.net/man/1/fstack)** (1) **[fstep](https://linux.die.net/man/1/fstep)** (1) **[ftrace](https://linux.die.net/man/1/ftrace)** (1)

## Bugs

Report bugs to [http://sources.redhat.com/frysk/](http://sources.redhat.com/frysk/) : *http:/sources.redhat.com/frysk* .

## Referenced By

**[fexe](https://linux.die.net/man/1/fexe)** (1), **[fltrace](https://linux.die.net/man/1/fltrace)** (1)