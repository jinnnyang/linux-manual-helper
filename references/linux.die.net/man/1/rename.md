---
title: "rename(1): Rename files - Linux man page"
source: "https://linux.die.net/man/1/rename"
---

# rename(1) - Linux man page

## Name

rename - Rename files

## Synopsis

**rename** *from to file* ...  
**rename -V**

## Description

**rename** will rename the specified files by replacing the first occurrence of *from* in their name by *to* .

**-V** , **--version**
: Display version information and exit.

For example, given the files
: 
  *foo1* , ..., *foo9* , *foo10* , ..., *foo278* , the commands
  
  > ```
  > rename foo foo0 foo?
  > rename foo foo0 foo??
  > ```

will turn them into *foo001* , ..., *foo009* , *foo010* , ..., *foo278* .

And

> ```
> rename .htm .html *.htm
> ```

will fix the extension of your html files.

## See Also

***mmv** (1)* , ***[mv](https://linux.die.net/man/1/mv)** (1)*

## Availability

The rename command is part of the util-linux-ng package and is available from [ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/](ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/).

## Referenced By

**[strverscmp](https://linux.die.net/man/3/strverscmp)** (3)