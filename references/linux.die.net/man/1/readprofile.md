---
title: "readprofile(1): read kernel profiling info - Linux man pagetemu"
source: "https://linux.die.net/man/1/readprofile"
---

# readprofile(1) - Linux man page

## Name

readprofile - a tool to read kernel profiling information

## Synopsis

**readprofile** [ *options* ]

## Version

This manpage documents version 2.0 of the program.

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENvy1CFnEyJx9HWYGJLNVuY&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR517P584MluO24QNTpnnFga3ZV-Y1iKyIb92EqtxooJzIx8G5ptlYGegf_ndy2GPiOzXM3kifDLz06LCdJWJp50hughQ)

The **readprofile** command uses the **/proc/profile** information to print ascii data on standard output. The output is organized in three columns: the first is the number of clock ticks, the second is the name of the C function in the kernel where those many ticks occurred, and the third is the normalized 'load' of the procedure, calculated as a ratio between the number of ticks and the length of the procedure. The output is filled with blanks to ease readability.

Available command line options are the following:

**-m** *mapfile*
: Specify a mapfile, which by default is **/usr/src/linux/System.map.** You should specify the map file on cmdline if your current kernel isn't the last one you compiled, or if you keep System.map elsewhere. If the name of the map file ends with '.gz' it is decompressed on the fly.

**-p** *pro-file*
: Specify a different profiling buffer, which by default is **/proc/profile.** Using a different pro-file is useful if you want to 'freeze' the kernel profiling at some time and read it later. The **/proc/profile** file can be copied using 'cat' or 'cp'. There is no more support for compressed profile buffers, like in **readprofile-1.1,** because the program needs to know the size of the buffer in advance.

**-i**

Info. This makes **readprofile** only print the profiling step used by the kernel. The profiling step is the resolution of the profiling buffer, and is chosen during kernel configuration (through 'make config'), or in the kernel's command line. If the **-t** (terse) switch is used together with **-i** only the decimal number is printed.

**-a**

Print all symbols in the mapfile. By default the procedures with 0 reported ticks are not printed.

**-b**

Print individual histogram-bin counts.

**-r**

Reset the profiling buffer. This can only be invoked by root, because **/proc/profile** is readable by everybody but writable only by the superuser. However, you can make **readprofile** setuid 0, in order to reset the buffer without gaining privileges.
**-M** *multiplier*
: On some architectures it is possible to alter the frequency at which the kernel delivers profiling interrupts to each CPU. This option allows you to set the frequency, as a multiplier of the system clock frequency, HZ. This is supported on i386-SMP (2.2 and 2.4 kernel) and also on sparc-SMP and sparc64-SMP (2.4 kernel). This option also resets the profiling buffer, and requires superuser privileges.

**-v**

Verbose. The output is organized in four columns and filled with blanks. The first column is the RAM address of a kernel function, the second is the name of the function, the third is the number of clock ticks and the last is the normalized load.

**-V**

Version. This makes **readprofile** print its version number and exit.

## Examples

Browse the profiling buffer ordering by clock ticks:

```
readprofile | sort -nr | less
```

Print the 20 most loaded procedures:

```
readprofile | sort -nr +2 | head -20
```

Print only filesystem profile:

```
readprofile | grep _ext2
```

Look at all the kernel information, with ram addresses"

```
readprofile -av | less
```

Browse a 'freezed' profile buffer for a non current kernel:

```
readprofile -p ~/profile.freeze -m /zImage.map.gz
```

Request profiling at 2kHz per CPU, and reset the profiling buffer

```
sudo readprofile -M 20
```

## Bugs

**readprofile** only works with an 1.3.x or newer kernel, because **/proc/profile** changed in the step from 1.2 to 1.3

This program only works with ELF kernels. The change for a.out kernels is trivial, and left as an exercise to the a.out user.

To enable profiling, the kernel must be rebooted, because no profiling module is available, and it wouldn't be easy to build. To enable profiling, you can specify "profile=2" (or another number) on the kernel commandline. The number you specify is the two-exponent used as profiling step.

Profiling is disabled when interrupts are inhibited. This means that many profiling ticks happen when interrupts are re-enabled. Watch out for misleading information.

## Files

```
/proc/profile              A binary snapshot of the profiling buffer.
/usr/src/linux/System.map  The symbol table for the kernel.
/usr/src/linux/*           The program being profiled :-)
```

## Availability

The readprofile command is part of the util-linux-ng package and is available from [ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/](ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/).

## Referenced By

**[oprofile](https://linux.die.net/man/1/oprofile)** (1), **[proc](https://linux.die.net/man/5/proc)** (5)