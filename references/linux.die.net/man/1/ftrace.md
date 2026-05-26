---
title: ftrace(1) - Linux man page
source: "https://linux.die.net/man/1/ftrace"
---

# ftrace(1) - Linux man page

## Name

ftrace - Runs the frysk systemcall tracing utility

## Synopsis

**ftrace**

## Description

**ftrace** Runs the frysk systemcall tracing utility.

ftrace is a small utility that uses the frysk engine to trace systemcalls in a similar manner to strace.

## Example

ftrace command

ftrace pid

## See Also

**[funit](https://linux.die.net/man/8/funit)** (8) **[fcatch](https://linux.die.net/man/1/fcatch)** (1) **[fcore](https://linux.die.net/man/1/fcore)** (1) **[fstack](https://linux.die.net/man/1/fstack)** (1) **[fstep](https://linux.die.net/man/1/fstep)** (1)

## Bugs

The option parser is greedy when looking for options so running ftrace on a program that uses options can be a problem, use -- to split between ftrace and the program. So change from:

: ~/prefix/bin/ftrace ~/prefix/lib64/frysk/funit --arch 32 frysk.proc.TestAbandon

to
: ~/prefix/bin/ftrace -- ~/prefix/lib64/frysk/funit --arch 32 frysk.proc.TestAbandon

Report bugs to [http://sources.redhat.com/ftrace/](http://sources.redhat.com/ftrace/) : *http:/sources.redhat.com/ftrace* .

## Referenced By

**[fexe](https://linux.die.net/man/1/fexe)** (1), **[fhpd](https://linux.die.net/man/1/fhpd)** (1), **[fltrace](https://linux.die.net/man/1/fltrace)** (1), **[frysk](https://linux.die.net/man/1/frysk)** (1)