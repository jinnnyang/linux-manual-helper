---
title: "pdldoc(1): shell interface to PDL documentation - Linux man page"
source: "https://linux.die.net/man/1/pdldoc"
---

# pdldoc(1) - Linux man page

## Name

pdldoc - shell interface to PDL documentation

## Synopsis

**pdldoc** <text>

**pdldoc** [ **-a** ] [ **-b** ] [ **-h** ] [ **-s** ] [ **-u** ] <text>

## Description

The aim of **pdldoc** is to provide the same functionality as the "apropos", "help", "sig", "badinfo", and "usage" commands available in the perldl shell.

Think of it as the PDL equivalent of "perldoc -f".

## Options

**-h** help

: print documentation about a PDL function or module or show a PDL manual. This is the default option.

**-a** apropos
: Regex search PDL documentation database.

**-b** badinfo
: Information on the support for bad values provided by the function.

**-s** sig
: prints signature of PDL function.

**-u** usage
: Prints usage information for a PDL function.

## Version

This is pdldoc v0.2.

## Author

Doug Burke <[burke@ifa.hawaii.edu](mailto:burke@ifa.hawaii.edu)>.