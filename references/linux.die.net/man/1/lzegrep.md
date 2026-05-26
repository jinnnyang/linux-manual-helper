---
title: "lzegrep(1): search compressed files for regex - Linux man page"
source: "https://linux.die.net/man/1/lzegrep"
---

# lzegrep(1) - Linux man page

## Name

xzgrep - search compressed files for a regular expression

## Synopsis

**xzgrep** [ *grep_options* ] [ **-e** ] *pattern file* ...  
**xzegrep** ...  
**xzfgrep** ...  
**lzgrep** ...  
**lzegrep** ...  
**lzfgrep** ...

## Description

**xzgrep** invokes ***[grep](https://linux.die.net/man/1/grep)** (1)* on *files* which may be either uncompressed or compressed with ***[xz](https://linux.die.net/man/1/xz)** (1)* , ***[lzma](https://linux.die.net/man/1/lzma)** (1)* , ***[gzip](https://linux.die.net/man/1/gzip)** (1)* , or ***[bzip2](https://linux.die.net/man/1/bzip2)** (1)* . All options specified are passed directly to ***[grep](https://linux.die.net/man/1/grep)** (1)* .

If no *file* is specified, then the standard input is decompressed if necessary and fed to ***[grep](https://linux.die.net/man/1/grep)** (1)* . When reading from standard input, ***[gzip](https://linux.die.net/man/1/gzip)** (1)* and ***[bzip2](https://linux.die.net/man/1/bzip2)** (1)* compressed files are not supported.

If **xzgrep** is invoked as **xzegrep** or **xzfgrep** then ***[egrep](https://linux.die.net/man/1/egrep)** (1)* or ***[fgrep](https://linux.die.net/man/1/fgrep)** (1)* is used instead of ***[grep](https://linux.die.net/man/1/grep)** (1)* . The same applies to names **lzgrep** , **lzegrep** , and **lzfgrep** , which are provided for backward compatibility with LZMA Utils.

## Environment

**GREP**
: If the **GREP** environment variable is set, **xzgrep** uses it instead of ***[grep](https://linux.die.net/man/1/grep)** (1)* , ***[egrep](https://linux.die.net/man/1/egrep)** (1)* , or ***[fgrep](https://linux.die.net/man/1/fgrep)** (1)* .

## See Also

***[grep](https://linux.die.net/man/1/grep)** (1)* , ***[xz](https://linux.die.net/man/1/xz)** (1)* , ***[gzip](https://linux.die.net/man/1/gzip)** (1)* , ***[bzip2](https://linux.die.net/man/1/bzip2)** (1)* , ***[zgrep](https://linux.die.net/man/1/zgrep)** (1)*