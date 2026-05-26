---
title: "hcc(1): Compile LAM/MPI C/C++ programs - Linux man page"
source: "https://linux.die.net/man/1/hcc"
---

# hcc(1) - Linux man page

## Name

mpicc, mpiCC, hcc, hcp - Compile LAM/MPI C/C++ programs.

## Syntax

hcc [-showme] ...

hcp [-showme] ...

## Options

-showme
: Does not invoke the underlying C/C++ compiler. Instead, it shows the command line that would be executed to compile the C/C++ program.

See ***cc** (1)* and ***CC** (1)* (or whatever your underlying C/C++ compilers are) for all other options.

## Description

The names *hcc* and *hcp* have been deprecated in favor of *mpicc* and *mpiCC* . Please see their corresponding man pages.

## See Also

***cc** (1)* , ***CC** (1)* , ***[ld](https://linux.die.net/man/1/ld)** (1)* , ***[mpicc](https://linux.die.net/man/1/mpicc)** (1)* , ***[mpicc](https://linux.die.net/man/1/mpicc)** (1)* , ***[mpif77](https://linux.die.net/man/1/mpif77)** (1)*