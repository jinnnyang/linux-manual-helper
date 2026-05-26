---
title: ujconv(1) - Linux man page
source: "https://linux.die.net/man/1/ujconv"
---

# ujconv(1) - Linux man page

## Name

ujconv -- reinvented **[iconv](https://linux.die.net/man/1/iconv)** (1) using Unicode::Japanese

## Synopsis

```
ujconv [-f from_encoding] [-t to_encoding] [-s string] [files...]
ujconv -l
ujconv -h
ujconv -V
```

## Version

ujconv 0.02

## Description

**ujconv** is an iconv-like tool which is written in perl using Unicode::Japanese.

**ujconv** reads text from STDIN or files, convert them, and print them to STDOUT .

Available options are as follows. Each options can be in short form (-f) or long form (--from):

-f,--from *from_encoding*
: Convert characters from *from_encoding* . Unlike **iconv** this option can be omitted. In that case, the encoding of the input is guessed by **ujconv** .

-t,--to *to_encoding*
: Convert characters to *to_encoding* .

-s,--string *string*
: Input from the argument string instead of file or STDIN .

-l,--list
: List all available encodings, one name per each lines.

-h,--help
: Print a short help message.

-V,--version
: Print the version of **ujconv** .

## See Also

Unicode::Japanese, **[piconv](https://linux.die.net/man/1/piconv)** (1), **[iconv](https://linux.die.net/man/1/iconv)** (1), ujguess