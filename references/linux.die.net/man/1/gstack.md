---
title: "gstack(1): print stack trace of running process - Linux man page"
source: "https://linux.die.net/man/1/gstack"
---

# gstack(1) - Linux man page

## Name

gstack - print a stack trace of a running process

## Synopsis

**gstack** pid

## Description

**gstack** attaches to the active process named by the **pid** on the command line, and prints out an execution stack trace. If ELF symbols exist in the binary (usually the case unless you have run ***[strip](https://linux.die.net/man/1/strip)** (1)* ), then symbolic addresses are printed as well.

If the process is part of a thread group, then **gstack** will print out a stack trace for each of the threads in the group.

## See Also

***[nm](https://linux.die.net/man/1/nm)** (1)* , ***[ptrace](https://linux.die.net/man/2/ptrace)** (2)* , ***[gdb](https://linux.die.net/man/1/gdb)** (1)*

## Authors

Ross Thompson <[ross@whatsis.com](mailto:ross@whatsis.com)>

Red Hat, Inc. <[http://bugzilla.redhat.com/bugzilla](http://bugzilla.redhat.com/bugzilla)>