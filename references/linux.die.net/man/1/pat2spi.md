---
title: pat2spi(1) - Linux man page
source: "https://linux.die.net/man/1/pat2spi"
---

# pat2spi(1) - Linux man page

## Name

*pat2spi* , PAT ALLIANCE format translator to Spice PWL format

## Synopsis

**pat2spi** [ *-slope natural_value* ] *In_filename Out_filename*

## Description

**pat2spi** is a translator from ALLIANCE pattern format ( *".pat"* ) to spice PWL format ( *".spi"* ). An optional slope parameter can be used to specify the slope value in pico second.

## Example

Converts adder4.pat using PWL commands and generates the file spice_pattern.spi (that could be used in a SPICE testbench for example).

pat2spi -slope 100 adder4 spice_pattern

## See Also

**[asimut](https://linux.die.net/man/1/asimut)** (1), **[pat](https://linux.die.net/man/5/pat)** (5)