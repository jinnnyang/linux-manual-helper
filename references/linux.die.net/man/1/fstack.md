---
title: "fstack(1): Runs frysk stack trace utility - Linux man page"
source: "https://linux.die.net/man/1/fstack"
---

# fstack(1) - Linux man page

## Name

fstack - Runs the frysk stack trace utility

## Synopsis

**fstack** [ **--console** *LOG=LEVEL,...* ] [ **--log** *LOG=LEVEL,...* ] *pids* ...

## Description

**fstack** Runs the frysk stack tracing utility.

fstack is a small utility that uses the frysk engine to display a process stack in a similar manner to pstack.

**--console** *LOG=LEVEL,...*
: Enable logging to the console and at the specified log level. The log level can be: [ OFF | SEVERE | WARNING | INFO | CONFIG | FINE | FINER | FINEST].

**--log** *LOG=LEVEL,...*
: Specify the file logging level. The log level can be: [ OFF | SEVERE | WARNING | INFO | CONFIG | FINE | FINER | FINEST].

## Example

fstack pid [...]

## See Also

**[funit](https://linux.die.net/man/8/funit)** (8) **[fcatch](https://linux.die.net/man/1/fcatch)** (1) **fstack** (1) **[fstep](https://linux.die.net/man/1/fstep)** (1) **[ftrace](https://linux.die.net/man/1/ftrace)** (1)

## Bugs

Report bugs to [http://sources.redhat.com/frysk/](http://sources.redhat.com/frysk/) : *http:/sources.redhat.com/frysk* .

## Referenced By

**[fcore](https://linux.die.net/man/1/fcore)** (1), **[fexe](https://linux.die.net/man/1/fexe)** (1), **[fhpd](https://linux.die.net/man/1/fhpd)** (1), **[fltrace](https://linux.die.net/man/1/fltrace)** (1), **[frysk](https://linux.die.net/man/1/frysk)** (1)