---
title: "lamrestart(1): restart LAM/MPI program - Linux man page"
source: "https://linux.die.net/man/1/lamrestart"
---

# lamrestart(1) - Linux man page

## Name

lamrestart - restart a LAM/MPI program.

## Syntax

lamrestart <-ssi cr self|blcr] <-ssi cr_restart_args argstompirun> <-ssi cr_blcr_context_file contextfile>

## Options

**-h** Print useful information on this command.

## Description

A MPI application can be restarted using *lamrestart* .

*lamrestart* calls the module-specific restart function. If the selected SSI module is 'self', the SSI parameter specifying the arguments to be passed to mpirun should also be given as an argument to *lamrestart* . In case the 'blcr' Checkpoint/Restart module is specified as the 'cr' SSI parameter, the location of the context file should be passed as an argument to *lamrestart* .

## Examples

lamrestart -ssi cr self -ssi cr_restart_args "-ssi cr_self_prefix foo -np 2 /location/of/application"

: Restart application on 2 nodes. Note that it is assumed that the application has a function named 'foo_restart', failing which *mpirun* aborts.

lamrestart -ssi cr blcr -ssi cr_blcr_context_file /path/to/context/file
: Restart mpirun using the specified context file. The context file is the file that was saved during checkpoint time.

## See Also

**[lamcheckpoint](https://linux.die.net/man/1/lamcheckpoint)** (1), **[lamboot](https://linux.die.net/man/1/lamboot)** (1), **[lamhalt](https://linux.die.net/man/1/lamhalt)** (1), **[hboot](https://linux.die.net/man/1/hboot)** (1), **[lamwipe](https://linux.die.net/man/1/lamwipe)** (1), **[tkill](https://linux.die.net/man/1/tkill)** (1), **[bhost](https://linux.die.net/man/5/bhost)** (5), **[conf](https://linux.die.net/man/5/conf)** (5), **[lamssi_boot](https://linux.die.net/man/7/lamssi_boot)** (7)