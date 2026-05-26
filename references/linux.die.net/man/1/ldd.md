---
title: "ldd(1): print shared library dependencies - Linux man page"
source: "https://linux.die.net/man/1/ldd"
---

# ldd(1) - Linux man page

## Name

ldd - print shared library dependencies

## Synopsis

**ldd** [OPTION]... FILE...

## Description

**ldd** prints the shared libraries required by each program or shared library specified on the command line.

### Security

In the usual case, **ldd** invokes the standard dynamic linker (see ***[ld.so](https://linux.die.net/man/8/ld.so)** (8)* ) with the **LD_TRACE_LOADED_OBJECTS** environment variable set to 1, which causes the linker to display the library dependencies. Be aware, however, that in some circumstances, some versions of **ldd** may attempt to obtain the dependency information by directly executing the program. Thus, you should *never* employ **ldd** on an untrusted executable, since this may result in the execution of arbitrary code. A safer alternative when dealing with untrusted executables is:

$ objdump -p /path/to/program | grep NEEDED

## Options

**--version**
: Print the version number of **ldd** .

**-v --verbose**
: Print all information, including, for example, symbol versioning information.

**-u --unused**
: Print unused direct dependencies. (Since glibc 2.3.4.)

**-d --data-relocs**
: Perform relocations and report any missing objects (ELF only).

**-r --function-relocs**
: Perform relocations for both data objects and functions, and report any missing objects or functions (ELF only).

**--help**
: Usage information.

## Notes

The standard version of **ldd** comes with glibc2. Libc5 came with an older version, still present on some systems. The long options are not supported by the libc5 version. On the other hand, the glibc2 version does not support **-V** and only has the equivalent **--version** .

The libc5 version of this program will use the name of a library given on the command line as-is when it contains a aq/aq; otherwise it searches for the library in the standard locations. To run it on a shared library in the current directory, prefix the name with "./".

## Bugs

**ldd** does not work on a.out shared libraries.

**ldd** does not work with some extremely old a.out programs which were built before **ldd** support was added to the compiler releases. If you use **ldd** on one of these programs, the program will attempt to run with *argc* = 0 and the results will be unpredictable.

## See Also

***[ld.so](https://linux.die.net/man/8/ld.so)** (8)* , ***[ldconfig](https://linux.die.net/man/8/ldconfig)** (8)*

## Referenced By

**[dl_iterate_phdr](https://linux.die.net/man/3/dl_iterate_phdr)** (3), **[dlopen](https://linux.die.net/man/3/dlopen)** (3), **[dstat](https://linux.die.net/man/1/dstat)** (1), **[fakechroot](https://linux.die.net/man/1/fakechroot)** (1), **[jk_init](https://linux.die.net/man/8/jk_init)** (8), **[prelink](https://linux.die.net/man/8/prelink)** (8), **[rtld-audit](https://linux.die.net/man/7/rtld-audit)** (7), **[uselib](https://linux.die.net/man/2/uselib)** (2)