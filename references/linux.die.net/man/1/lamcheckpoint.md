---
title: "lamcheckpoint(1): Checkpoint LAM/MPI job - Linux man page"
source: "https://linux.die.net/man/1/lamcheckpoint"
---

# lamcheckpoint(1) - Linux man page

## Name

lamcheckpoint - Checkpoint a LAM/MPI job.

## Syntax

lamcheckpoint <-ssi cr self|blcr> <-pid pidofmpirun>

## Options

**-h**
: Print the command help menu.

## Description

The *lamcheckpoint* tool checkpoints the LAM software on each of the nodes that were initially booted with *lamboot* and/or *lamgrow* . *lamcheckpoint* calls the checkpoint function specific to the specified SSI module.

The arguments to *lamcheckpoint* should contain the SSI parameter indicating the name of the Checkpoint module At present, there are only two Checkpoint modules namely, 'self' and 'blcr'. Regardless of the Checkpoint module selected, the pid of mpirun should be given as an argument to *lamcheckpoint* .

## Examples

lamcheckpoint -ssi cr self -pid 1024
lamcheckpoint -ssi cr blcr -pid 1024 -ssi cr_blcr_base_dir /path/to/context/file/dir

## See Also

***[lamrestart](https://linux.die.net/man/1/lamrestart)** (1)* , ***[recon](https://linux.die.net/man/1/recon)** (1)* , ***[lamboot](https://linux.die.net/man/1/lamboot)** (1)* , ***[tkill](https://linux.die.net/man/1/tkill)** (1)* , ***[bhost](https://linux.die.net/man/5/bhost)** (5)* , ***[lam-helpfile](https://linux.die.net/man/5/lam-helpfile)** (5)* , ***[lamwipe](https://linux.die.net/man/1/lamwipe)** (1)*