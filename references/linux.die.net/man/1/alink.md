---
title: "alink(1): link object files created by AS - Linux man page"
source: "https://linux.die.net/man/1/alink"
---

# alink(1) - Linux man page

## Name

**alink - link (reloacatable) object files created by AS**

## Syntax

**alink** <source **file** (s)> <target file> [options]

## Description

alink will one day be a the linker companion tool to asl. It is work in progress, and it won't be of much use for most users in its current state. Contact the author (see below) if you want to experiment with it.

## Command-line Parameters

**-v**
: 
  be more verbose while linking.

## National Language Support

alink supports national languages in the same way as AS. See the manual page for ***[asl](https://linux.die.net/man/1/asl)** (1)* for maore information about this.

## Return Codes

**alink** may return with the following codes:

1. no errors.
2. incorrect command line parameters.
3. I/O-error.
4. An input file had an incorrect format.

## Examples

## Tips

Calling ALINK without any arguments will print a short help listing all command line parameters.

## See Also

***[asl](https://linux.die.net/man/1/asl)** (1)* , ***[pbind](https://linux.die.net/man/1/pbind)** (1)* , ***[plist](https://linux.die.net/man/1/plist)** (1) **[p2hex](https://linux.die.net/man/1/p2hex)** (1)* , ***[p2bin](https://linux.die.net/man/1/p2bin)** (1)*

## Bugs

In its current (incomplete) state, this program is a bug by itself ;-)

## **Author** (s)

Alfred Arnold ([alfred@ccac.rwth-aachen.de](mailto:alfred@ccac.rwth-aachen.de))