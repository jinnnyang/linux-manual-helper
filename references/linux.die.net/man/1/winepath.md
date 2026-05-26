---
title: winepath(1) - Linux man page
source: "https://linux.die.net/man/1/winepath"
---

# winepath(1) - Linux man page

## Name

winepath - Tool to convert Unix paths to/from Win32 paths

## Synopsis

**winepath** *option* ***{path}***

## Description

**winepath** is a tool to convert a Unix path to/from a Win32 (short/long) path. compatible with its Microsoft Windows counterpart.

If more than one option is given then the input paths are output in all formats specified, in the order long, short, Unix, Windows. If no option is given the default output is Unix format.

## Options

-u, --unix
: converts a Windows path to a Unix path.

-w, \--windows
: converts a Unix path to a long Windows path.

-l, \--long
: converts the short Windows path of an existing file or directory to the long format.

-s, \--short
: converts the long Windows path of an existing file or directory to the short format.

-0
: separate output with \0 character, instead of a newline.

-h, \--help
: shows winepath help message and exit.

-v, \--version
: shows version information and exit.

## See Also

***[wine](https://linux.die.net/man/1/wine)** (1)*