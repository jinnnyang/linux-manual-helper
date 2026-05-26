---
title: intel_reg_read(1) - Linux man page
source: "https://linux.die.net/man/1/intel_reg_read"
---

# intel_reg_read(1) - Linux man page

## Name

intel_reg_read - Reads an Intel GPU register value

## Synopsis

**intel_reg_read *register***

## Description

**intel_reg_read** is a tool to read Intel GPU registers, for use in debugging. The *register* argument is given as hexadecimal.

## Examples

intel_reg_read 0x61230
: Shows the register value for the first internal panel fitter.