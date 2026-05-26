---
title: katalyzer(1) - Linux man page
source: "https://linux.die.net/man/1/katalyzer"
---

# katalyzer(1) - Linux man page

## Name

katalyzer - analyzes Kate streams and displays various information about them.

## Synopsis

**katalyzer [-hV] [-l** *types* **] [-l!]** [ infile ]

## Description

**katalyzer** analyzes Kate streams and displays information about them. The type of information to select is selectable on the command line. Several multiplexed Kate streams may be analyzed at the same time.

## Options

**-h**
: Show command line help.

**-V**
: Show version information.

**-l** types
: Select the types of information to log, from the list below. These characters may be concatenated in a single -l option, as, eg, **ls** does (eg, **katalyzer** -l Ttv). Refer to the **katalyzer** command line help for a fully up to date list of types. e: errors  
  p: packet  
  c: container specific information  
  T: Timing  
  t: text  
  v: event  
  d: dump page and packets  
  S: statistics  
  -: miscellaneous information that doesn't belong in any other type

**-l!**
: Shorthand to select all information to log.

## Examples

Analyzes any Kate stream in an Ogg file:

katalyzer input.ogg

Analyzes any Kate stream in an Ogg file, displaying only errors:

katalyzer -l e input.ogg

## See Also

***[katedec](https://linux.die.net/man/1/katedec)** (1)* , ***[kateenc](https://linux.die.net/man/1/kateenc)** (1)*

## Referenced By

**[katedj](https://linux.die.net/man/1/katedj)** (1)