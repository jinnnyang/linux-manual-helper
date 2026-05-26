---
title: "mcookie(1): make magic cookies for xauth - Linux man page"
source: "https://linux.die.net/man/1/mcookie"
---

# mcookie(1) - Linux man page

## Name

mcookie - generate magic cookies for xauth

## Synopsis

**mcookie** [ **-v** ] [ **-f** *filename* ]

## Description

**mcookie** generates a 128-bit random hexadecimal number for use with the X authority system. Typical usage:

> xauth add :0 . 'mcookie'

The "random" number generated is actually the output of the MD5 message digest fed with various pieces of random information: the current time, the process id, the parent process id, the contents of an input file (if **-f** is specified), and several bytes of information from the first of the following devices which is present: */dev/random* , */dev/urandom* , files in */proc* , */dev/audio* .

## Bugs

The entropy in the generated 128-bit is probably quite small (and, therefore, vulnerable to attack) unless a non-pseudorandom number generator is used (e.g., */dev/random* under Linux).

It is assumed that none of the devices opened will block.

## Files

*/dev/random*  
*/dev/urandom*  
*/dev/audio*  
*/proc/stat*  
*/proc/loadavg*

## See Also

***X** (1)* , ***[xauth](https://linux.die.net/man/1/xauth)** (1)* , ***[md5sum](https://linux.die.net/man/1/md5sum)** (1)*

## Availability

The mcookie command is part of the util-linux-ng package and is available from [ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/](ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/).

## Referenced By

**[mkxauth](https://linux.die.net/man/1/mkxauth)** (1)