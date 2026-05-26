---
title: sgmlcheck(1) - Linux man page
source: "https://linux.die.net/man/1/sgmlcheck"
---

# sgmlcheck(1) - Linux man page

## Name

sgmlcheck - check the syntax of an LinuxDoc DTD sgml source file

## Synopsis

**sgmlcheck** *file* [.sgml]

## Description

**sgmlcheck** is an old and obsoleted form of the SGML source checker command of LinuxDoc-Tools. It is recommended to switch the new form **linuxdoc -B check** now. It runs an SGML parse on the specified document source. Any errors are reported to standard output. No formatted version of the source is produced.

Note that **sgmlcheck** preprocesses the LinuxDoc DTD SGML source, doing the conditionalization described by any <#if></#if> and <#unless></#unless> tags. Document sources containing these tags will confuse a standalone SGML parser.

## Options

None. The generic options described in ***[linuxdoc](https://linux.die.net/man/1/linuxdoc)** (1)* are accepted, but have no effect (except for -D).

## Files

Many files and executables in /usr/share/linuxdoc-tools and /usr/bin are used.

## Bugs

None known.

## Author

Originally written by Cees de Groot <[cg@cdegroot.com](mailto:cg@cdegroot.com)> as sgmlcheck for SGML-Tools v1. Currently maintained by Taketoshi Sano <[sano@debian.org](mailto:sano@debian.org)> for Linuxdoc-Tools.

## See Also

***[linuxdoc](https://linux.die.net/man/1/linuxdoc)** (1)* , ***[sgml2html](https://linux.die.net/man/1/sgml2html)** (1)* , ***[sgml2info](https://linux.die.net/man/1/sgml2info)** (1)* , ***[sgml2latex](https://linux.die.net/man/1/sgml2latex)** (1)* , ***[sgml2rtf](https://linux.die.net/man/1/sgml2rtf)** (1)* , ***[sgml2txt](https://linux.die.net/man/1/sgml2txt)** (1)* .

## Referenced By

**[sgml2lyx](https://linux.die.net/man/1/sgml2lyx)** (1)