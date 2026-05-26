---
title: sgml2info(1) - Linux man page
source: "https://linux.die.net/man/1/sgml2info"
---

# sgml2info(1) - Linux man page

## Name

sgml2info - create GNU info output from a LinuxDoc DTD SGML source file

## Synopsis

**sgml2info [generic-option...]** *file* [.sgml]

## Description

**sgml2info** is an old and obsoleted form of the info converter command of LinuxDoc-Tools. It is recommended to switch the new form **linuxdoc -B info** now. This converts a LinuxDoc DTD SGML source file to GNU info format. Output will appear in *file.info* where *file* is the name of the SGML source file.

The attribute/value pair "output=info" is set for conditionals.

## Options

**sgml2info** accepts all the generic options described in ***[linuxdoc](https://linux.die.net/man/1/linuxdoc)** (1)* .

file
: specifies the SGML source file, named either *file* or *file.sgml*

## Files

Many files and executables in /usr/share/linuxdoc-tools are used.

## Author

Originally written by Christian Schwarz <[schwarz@monet.m.isar.de](mailto:schwarz@monet.m.isar.de)>, Greg Hankins <[greg.hankins@cc.gatech.edu](mailto:greg.hankins@cc.gatech.edu)>, Cees de Groot <[cg@cdegroot.com](mailto:cg@cdegroot.com)>. Currently maintained by Taketoshi Sano <[sano@debian.org](mailto:sano@debian.org)> for Linuxdoc-Tools.

## See Also

***[linuxdoc](https://linux.die.net/man/1/linuxdoc)** (1)* , ***[sgml2html](https://linux.die.net/man/1/sgml2html)** (1)* , ***[sgml2latex](https://linux.die.net/man/1/sgml2latex)** (1)* , ***[sgml2lyx](https://linux.die.net/man/1/sgml2lyx)** (1)* , ***[sgml2rtf](https://linux.die.net/man/1/sgml2rtf)** (1)* , ***[sgml2txt](https://linux.die.net/man/1/sgml2txt)** (1)* , ***[sgmlcheck](https://linux.die.net/man/1/sgmlcheck)** (1)* .