---
title: mpif77(1) - Linux man page
source: "https://linux.die.net/man/1/mpif77"
---

# mpif77(1) - Linux man page

## Name

mpif77 - Compiles and links MPI programs written in Fortran 77

## Description

This command can be used to compile and link MPI programs written in Fortran 77. It provides the options and any special libraries that are needed to compile and link MPI programs.

It is important to use this command (or a *Makefile* processed with *mpireconfig* ) particularly when linking programs, as it provides the necessary libraries. It can also simplify the use of the MPE profiling libraries, through the use of the *-mpilog* , *-mpitrace* , and *-mpianim* commands.

## Command Line Arguments

**-mpilog**

: - Build version that generate MPE log files

**-mpitrace**
: - Build version that generates traces

**-mpianim**
: - Build version that generates real-time animation

**-show**

- Show the commands that would be used without runnning them

**-help**

- Give short help

**-echo**

- Show exactly what this program is doing. This option should normally not be used.

**others**

- are passed to the compiler or linker. For example, *-c* causes files to be compiled, *-g* selects compilation with debugging on most systems, and *-o name* causes linking with the output executable given the name *name* .

## Environment Variables

The environment variables *MPICH_F77* and *MPICH_F77LINKER* may be used to select different Fortran 77 compiler and linker. Note that since MPICH is built with a particular C and Fortran compiler, change the compilers used can cause problems. Use this only if you could intermix code compiled with the different compilers.

## Examples

To compile a single file *foo.f* , use

```
mpif77 -c foo.f
```

To link the output and make an executable, use

```
mpif77 -o foo foo.o
```

Combining compilation and linking in a single command

```
mpif77 -o foo foo.f
```

is a convenient way to build simple programs.

## See Also

mpicc, mpireconfig

## Location

/home/MPI/mansrc/commands

## Referenced By

**[hcp](https://linux.die.net/man/1/hcp)** (1), **[hf77](https://linux.die.net/man/1/hf77)** (1), **[lam](https://linux.die.net/man/7/lam)** (7), **[lam-helpfile](https://linux.die.net/man/5/lam-helpfile)** (5), **[libmpi](https://linux.die.net/man/7/libmpi)** (7), **[mpi](https://linux.die.net/man/7/mpi)** (7), **[opal_wrapper](https://linux.die.net/man/1/opal_wrapper)** (1)