---
title: intel_reg_write(1) - Linux man page
source: "https://linux.die.net/man/1/intel_reg_write"
---

# intel_reg_write(1) - Linux man page

## Name

intel_reg_write - Set an Intel GPU register to a value

## Synopsis

**intel_reg_write *register value***

## Description

**intel_reg_write** is a tool to set Intel GPU registers to values, for use in speeding up debugging. The *register* and *value* arguments are given as hexadecimal.

## Examples

intel_reg_write 0x61230 0x0
: Disables the first internal panel fitter.