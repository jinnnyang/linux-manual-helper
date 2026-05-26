---
title: sgml2rtf(1) - Linux man page
source: "https://linux.die.net/man/1/sgml2rtf"
---

# sgml2rtf(1) - Linux man page

## Name

sgml2rtf - create RTF output from a LinuxDoc DTD SGML source file

## Synopsis

**sgml2rtf [generic_option...] [--twosplit]** *file* [.sgml]

## Description

**sgml2rtf** is an old and obsoleted form of the rtf converter command of LinuxDoc-Tools. It is recommended to switch the new form **linuxdoc -B rtf** now. It converts a LinuxDoc DTD SGML source file to RTF, the Rich Text Tormat used by the Microsoft Windows help system. Output will appear in the top level file *file.rtf* and *file-n.rtf* for each section, where *file* is the name of the SGML source file. The RTF output is tailored for compilation by the Windows Help Compiler (hc31.exe).

The attribute/value pair "output=rtf" is set for conditionals.

## Options

**sgml2rtf** accepts all the generic options described in ***[linuxdoc](https://linux.die.net/man/1/linuxdoc)** (1)* , **and:**

--twosplit, -2
: Splits files both at n. sections and n.m. subsections

file
: The SGML source file, named either *file* or *file.sgml*

## Files

Many files and executables in /usr/share/linuxdoc-tools and /usr/bin are used.

## Bugs

None known.

## Author

Originally written by Steve Tynor <[tynor@atlanta.twr.com](mailto:tynor@atlanta.twr.com)>, and Cees de Groot <[cg@pobox.com](mailto:cg@pobox.com)> for sgml-tools (v1). Currently maintained by Taketoshi Sano <[sano@debian.org](mailto:sano@debian.org)> for Linuxdoc-Tools.

## See Also

***[linuxdoc](https://linux.die.net/man/1/linuxdoc)** (1)* , ***[sgml2html](https://linux.die.net/man/1/sgml2html)** (1)* , ***[sgml2info](https://linux.die.net/man/1/sgml2info)** (1)* , ***[sgml2latex](https://linux.die.net/man/1/sgml2latex)** (1)* , ***[sgml2lyx](https://linux.die.net/man/1/sgml2lyx)** (1)* , ***[sgml2txt](https://linux.die.net/man/1/sgml2txt)** (1)* , ***[sgmlcheck](https://linux.die.net/man/1/sgmlcheck)** (1)* .