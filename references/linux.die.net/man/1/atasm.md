---
title: atasm(1) - Linux man page
source: "https://linux.die.net/man/1/atasm"
---

# atasm(1) - Linux man page

## Name

atasm - assembler targeted for the 6502 CPU with Atari-specific features

## Synopsis

**atasm [** *options* **]** *filename*

## Description

**atasm** assembles 6502 code to an Atari DOS executable, an Atari XFD disk image, or a raw binary file.

The syntax used is compatible with the Atari 8-bit assembler MAC/65, with a few extensions (notably 6502 illegal opcode support)

## Options

**-o** *filename*

: saves the object file to *filename* instead of *sourcefile* [.65o]

**-D** *symbol=value*
: Defines *symbol* to *value* before assembly begins. This is equivalent to inserting a line like **symbol=value** before the first line of the source file.

**-I** *directory*
: specifies a search directory for .INCLUDE directives

**-v**

prints assembly trace.

**-s**

prints symbol table when assembly is completed.

**-u**

enables undocumented opcodes. This is equivalent to using the **.OPT** ILL in the source file. Notice that this command-line paramter is overriden by any directives in the source files.
**-m** *filename*
: defines the template emulator state file.

**-x** *filename*
: saves object file to .XFD image *filename*

**-r**

saves object code as a raw binary image
**-f** *value*
: set the raw binary fill byte to *value*

## Notes

This man page is nowhere near complete. For full documentation, see **%/usr/share/doc/atasm-1.07d%/atasm.txt**