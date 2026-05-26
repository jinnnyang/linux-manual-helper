---
title: "col(1): filter reverse line feeds from input - Linux man page"
source: "https://linux.die.net/man/1/col"
---

# col(1) - Linux man page

## Name

**col** - filter reverse line feeds from input

## Synopsis

**col** [ **-bfpx** ] [ **-l** *num* ]

## Description

**Col** filters out reverse (and half reverse) line feeds so the output is in the correct order with only forward and half forward line feeds, and replaces white-space characters with tabs where possible. This can be useful in processing the output of **[nroff](https://linux.die.net/man/1/nroff)** (1) and **[tbl](https://linux.die.net/man/1/tbl)** (1).

**Col** reads from standard input and writes to standard output.

The options are as follows:

```
-b '       Do not output any backspaces, printing only the last characterwritten to each column position.
```

: 
  **-f** ' Forward half line feeds are permitted (''fine'' mode). Normally characters printed on a half line boundary are printed on the following line.
  
  **-p** ' Force unknown control sequences to be passed through unchanged. Normally, **col** will filter out any control sequences from the input other than those recognized and interpreted by itself, which are listed below.
  
  **-x** ' Output multiple spaces instead of tabs.
  
  **-l** *num*  
  Buffer at least *num* lines in memory. By default, 128 lines are buffered.
  
  The control sequences for carriage motion that **col** understands and their decimal values are listed in the following table:
  
  ESC-7' reverse line feed (escape then 7)  
  ESC-8' half reverse line feed (escape then 8)  
  ESC-9' half forward line feed (escape then 9)  
  backspace' moves back one column (8); ignored in the first column  
  carriage return  
  (13)  
  newline' forward line feed (10); also does carriage return  
  shift in' shift to normal character set (15)  
  shift out' shift to alternate character set (14)  
  space' moves forward one column (32)  
  tab' moves forward to next tab stop (9)  
  vertical tab' reverse line feed (11)
  
  All unrecognized control characters and escape sequences are discarded.
  
  **Col** keeps track of the character set as characters are read and makes sure the character set is correct when they are output.
  
  If the input attempts to back up to the last flushed line, **col** will display a warning message.
  
  ## See Also

**[expand](https://linux.die.net/man/1/expand)** (1), **[nroff](https://linux.die.net/man/1/nroff)** (1), **[tbl](https://linux.die.net/man/1/tbl)** (1)

## Standards

The **col** utility conforms to the Single UNIX Specification, Version 2. The **-l** option is an extension to the standard.

## History

A **col** command appeared in Version 6 AT&T UNIX.

## Availability

The col command is part of the util-linux-ng package and is available from [ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/](ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/).

BSD June 17, 1991 BSD

## Referenced By

**[colcrt](https://linux.die.net/man/1/colcrt)** (1), **[grotty](https://linux.die.net/man/1/grotty)** (1), **[man](https://linux.die.net/man/1/man)** (1), **[man.config](https://linux.die.net/man/5/man.config)** (5)