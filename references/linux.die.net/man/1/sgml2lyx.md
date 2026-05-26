---
title: sgml2lyx(1) - Linux man page
source: "https://linux.die.net/man/1/sgml2lyx"
---

# sgml2lyx(1) - Linux man page

## Name

sgml2lyx - create LyX output from a LinuxDoc DTD SGML source file

## Synopsis

**sgml2lyx [generic-option...]** *file* [.sgml]

## Description

**sgml2lyx** is an old and obsoleted form of the lyx converter command of LinuxDoc-Tools. It is recommended to switch the new form **linuxdoc -B lyx** now. It converts a LinuxDoc DTD SGML source file to LyX output. Output will appear in *file.lyx* where *file* is the name of the SGML source file.

The attribute/value pair "output=lyx" is set for conditionals.

## Options

**sgm2lyx** accepts all the generic options described in ***[linuxdoc](https://linux.die.net/man/1/linuxdoc)** (1)* .

file
: The SGML source file, named either *file* or *file.sgml*

## Files

Many files and executables in /usr/share/linuxdoc-tools and /usr/bin are used.

## Bugs

None known.

## Author

Originally written by Frank Pavageau <[frank@via.ecp.fr](mailto:frank@via.ecp.fr)> and Cees de Groot <[cg@cdegroot.com](mailto:cg@cdegroot.com)> as sgml2lyx. Currently maintained by Taketoshi Sano <[sano@debian.org](mailto:sano@debian.org)> for Linuxdoc-Tools.

## See Also

***[linuxdoc](https://linux.die.net/man/1/linuxdoc)** (1)* , ***[sgml2html](https://linux.die.net/man/1/sgml2html)** (1)* , ***[sgml2info](https://linux.die.net/man/1/sgml2info)** (1)* , ***[sgml2latex](https://linux.die.net/man/1/sgml2latex)** (1)* , ***[sgml2rtf](https://linux.die.net/man/1/sgml2rtf)** (1)* , ***[sgml2txt](https://linux.die.net/man/1/sgml2txt)** (1)* , ***[sgmlcheck](https://linux.die.net/man/1/sgmlcheck)** (1)* .