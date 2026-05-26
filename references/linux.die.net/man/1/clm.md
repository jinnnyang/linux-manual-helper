---
title: "clm(1): Clean compiler - Linux man page"
source: "https://linux.die.net/man/1/clm"
---

# clm(1) - Linux man page

## Name

clm - Clean compiler (make)

## Synopsis

clm -V clm [options] main_module_name [-o application_name]

## Description

Makes an application from clean (.icl and .dcl) **file** (s). The main_module_name should be specified without (.icl) extension.  
If '-o application_name' is not used, the name of the application is 'a.out'. (and is stored in the working directory)

## Configuration Options

-V
: print configuration information

-I path
: append 'path' to the search path.

-P pathlist
: search path is 'pathlist'.

## Project Options

-mv
: make verbose.

-ms
: make silent.

-O
: only generate object (.o) file of main module.

-S
: only generate assembly (.s) file of main module.

-ABC
: only generate abc (.abc) file of main module.

-PO
: only generate object (.o) files of modules in the project.

-PS
: only generate assembly (.s) files of modules in the project.

-PABC
: only generate abc (.abc) files of modules in the project.

-c
: only syntax check main module.

-lt
: list types.

-lat
: list all types.

-lset
: show types of functions for which not all strictness information has been exported.

-ns
: don't strip the application.

-l object_file
: include the object_file.

-sl link_options_file
: use link_options_file (SEE LINK OPTIONS FILES)

## Application Options

-h size
: heapsize is 'size' bytes. (default 2m)

-s size
: stack size is 'size' bytes. (default 512k)

-b
: basic only.

-nt
: don't show execution times.

-gc
: show heap size after garbage collection.

-st
: show stack sizes before garbage collection.

-gcm
: use marking/compacting collection instead of copying/compacting collection. (not on sparc)

-gci size
: initial heap size is 'size' bytes. (not on sparc)

-gcf n
: n times heap use after garbage collection is the new heap size. (not on sparc)

The generated application also recognizes these application options, and also:

-sc
: show constructors. (default)

-t
: show execution times. (default)

-ngc
: don't show heap size after garbage collection. (default)

-nst
: don't show stack sizes before garbage collection. (default)

-nr
: don't show the result of the program.

-gcm
: use copying/compacting collection. (not on sparc)

## Main Module Options

-w
: warnings. (default)

-ou
: compile time garbage collection for certain unique nodes.

-d
: generate readable code.

-sa
: strictness analysis. (default)

-v
: verbose.

And the opposite main module options:

-nw
: no warnings.

-nou
: no compile time garbage collection for unique nodes. (default)

-nd
: don't generate readable code. (default)

-nsa
: no strictness analysis.

-nv
: not verbose. (default)

## Code Generator Options

-ci
: check for index out of bounds errors at runtime.

## Making a Project

Clm makes a project in the following way:

1.
: All .icl files in the project which are no longer up to date are compiled. The .icl files in the project are the main module and all modules imported (directly and indirectly) by this module, except system modules. A .icl file is considered not up to date if:

-
: no corresponding .abc file exists for this module.

-
: the .abc file contains parallel code, does not contain stack lay out information or is generated with an other compiler version.

-
: the .abc file is older than a corresponding .icl or .dcl file.

-
: the .icl file is the main module and the .abc file is compiled with different compiler options (except for (not)verbose).

-
: the .abc file is older than any of the .dcl files which are imported by this module.

If a module has to be compiled the following compiler options are used:

-
: for the main module: the options specified to clm.

-
: for other modules: if a corresponding .abc file exists, the options which were use to generate this .abc file, otherwise the default options. So the compiler options are remembered (in the abc file) after the first successfull compilation. If you want to change the options for such modules, compile the module with -ABC, -S or -O and the required options. Then, if the compilation succeeds, the options are remembered.

2.
: Code is generated for all .abc files in the project which are no longer up to date. The .abc files in the project are all .abc files for which a corresponding clean module exists which is the main module, or is imported (directly or indirectly) by the main module. A .abc file is considered not up to date if:

-
: no corresponding .o file exists.

-
: the corresponding .o file is older than the .abc file.

After generating code for a module, the assembler is called.

3.
: An application is build using the linker.

## Finding Files

Clm searches files in the directories specified by the CLEANPATH environment variable. If the file is not found in any of these directories, it searches the clean library directory, then the working directory. CLEANPATH should contains a list of directories seperated by ':'.

The .abc,.s and .o files are normally generated in the same directory as the directory which contains the .icl file.

But it is possible to generate these files in an other directory by defining the environment variable CLEANABCPATH. clm will then search this directory first for .abc, .s and .o files.

It is also possible to generate .o files in an other directory by defining the environment variable CLEANOPATH. clm will then search .o files first in this directory. If CLEANABCPATH is also defined, it will not search the directory specified by CLEANABCPATH for .o files.

## Link Option Files

Link option files consist of two parts separated by an = sign.

The first section consists of options that are passed on to the linker by clm.

The second section lists all the modules that clm should *not* pass to the linker, because they are already combined in one of the libraries mentioned in the first section. clm does not check if these modules are up-to-date.

The names between parentheses are the modules on which the the first module depends.

## Referenced By

**[htoclean](https://linux.die.net/man/1/htoclean)** (1)