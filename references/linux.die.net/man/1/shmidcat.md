---
title: shmidcat(1) - Linux man page
source: "https://linux.die.net/man/1/shmidcat"
---

# shmidcat(1) - Linux man page

## Name

shmidcat - Copies stdin/file to a shared memory block for ***[gtkwave](https://linux.die.net/man/1/gtkwave)** (1)*

## Syntax

shmidcat [ *VCDFILE* ]

## Description

Copies either the file specified at the command line or stdin (if no file specified) line by line to a shared memory block. stdout will contain a shared memory ID which should be passed on to ***[gtkwave](https://linux.die.net/man/1/gtkwave)** (1)* .

## Examples

To run this program the standard way type:

cat whatever.vcd | shmidcat
: The shared memory ID is emitted to stdout.

shmidcat whatever.vcd | gtkwave -v -I whatever.sav
: GTKWave directly grabs the ID from stdin.

## Limitations

This program is mainly for illustrative and testing purposes only. Its primary use is for people who wish to write interactive VCD dumpers for ***[gtkwave](https://linux.die.net/man/1/gtkwave)** (1)* as its source code may be examined, particularly the emit_string() function. It can also be used to test if an existing VCD file will load properly in interactive mode. Note that it can also be used to redirect VCD files which are written into a pipe to ***[gtkwave](https://linux.die.net/man/1/gtkwave)** (1)* in a non-blocking fashion.

## Authors

Anthony Bybell <[bybell@nc.rr.com](mailto:bybell@nc.rr.com)>

## See Also

***[gtkwave](https://linux.die.net/man/1/gtkwave)** (1)*