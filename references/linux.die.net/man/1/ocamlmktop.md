---
title: "ocamlmktop(1): Building custom toplevel systems - Linux man page"
source: "https://linux.die.net/man/1/ocamlmktop"
---

# ocamlmktop(1) - Linux man page

## Name

ocamlmktop - Building custom toplevel systems

## Synopsis

**ocamlmktop** [ **-v** ] [ **-cclib** *libname* ] [ **-ccopt** *option* ] [ **-custom** [ **-o** *exec-file* ] [ **-I** *lib-dir* ] *filename* ...

## Description

The ***ocamlmktop** (1)* command builds Objective Caml toplevels that contain user code preloaded at start-up. The ***ocamlmktop** (1)* command takes as argument a set of *x* .cmo and *x* .cma files, and links them with the object files that implement the Objective Caml toplevel. If the **-custom** flag is given, C object files and libraries (.o and .a files) can also be given on the command line and are linked in the resulting toplevel.

## Options

The following command-line options are recognized by ***ocamlmktop** (1)* .

**-v**
: Print the version number of the compiler.

**-cclib -l** *libname*
: Pass the **-l** *libname* option to the C linker when linking in ''custom runtime'' mode (see the corresponding option for ***[ocamlc](https://linux.die.net/man/1/ocamlc)** (1)* .

**-ccopt**
: Pass the given option to the C compiler and linker, when linking in ''custom runtime'' mode. See the corresponding option for ***[ocamlc](https://linux.die.net/man/1/ocamlc)** (1)* .

**-custom**
: Link in ''custom runtime'' mode. See the corresponding option for ***[ocamlc](https://linux.die.net/man/1/ocamlc)** (1)* .

**-I** *directory*
: Add the given directory to the list of directories searched for compiled interface files (.cmo and .cma).

**-o** *exec-file*
: Specify the name of the toplevel file produced by the linker. The default is is **a.out** .

## See Also

***[ocamlc](https://linux.die.net/man/1/ocamlc)** (1)* .