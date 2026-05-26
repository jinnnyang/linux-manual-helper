---
title: rpgo(2) - Linux man page
source: "https://linux.die.net/man/2/rpgo"
---

# rpgo(2) - Linux man page

## Name

rpgo - Create a LAM process on a remote node from tagged storage.

## Synopsis

#include <kio.h>

int rpgo(int node, int loadtag, int flags, int argvtag, int *pid, int *idx);

## Arguments

node
: where new process will be created

loadtag
: storage tag for program file

flags
: runtime flags passed to new process

argvtag
: storage tag for null-terminated array of strings to be passed as command-line arguments to the new process

pid
: new process identifier (output)

idx
: new process index (output)

## Description

The executable program and the argument structure must already be loaded on the target node via the "flat storage" service. The program is typically loaded from a file with ***[rload](https://linux.die.net/man/2/rload)** (2)* . The argument structure is assumed to be packed contiguously: the null terminated array of string pointers followed immediately by the strings themselves. It is typically loaded to the target node with ***[rflat](https://linux.die.net/man/2/rflat)** (2)* . The storage tags, *loadtag* and *argvtag* , are erased from the target node after the call to *rpgo()* .

See ***[rploadgo](https://linux.die.net/man/2/rploadgo)** (2)* for valid process runtime flags.

## Errors

EBADTAG
: Either or both of *loadtag* and *argvtag* are invalid.

ENOPDESCRIPTORS
: The remote process descriptor table is full.

ENOFLDESCRIPTORS
: The table of strorage blocks (kept by the flat daemon) is full.

## See Also

***[rflat](https://linux.die.net/man/2/rflat)** (2)* , ***[rload](https://linux.die.net/man/2/rload)** (2)* , ***[rploadgo](https://linux.die.net/man/2/rploadgo)** (2)* , ***[rpwait](https://linux.die.net/man/2/rpwait)** (2)*

## Referenced By

**[rpcreate](https://linux.die.net/man/2/rpcreate)** (2)