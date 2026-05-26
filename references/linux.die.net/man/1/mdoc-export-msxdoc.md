---
title: mdoc-export-msxdoc(1) - Linux man page
source: "https://linux.die.net/man/1/mdoc-export-msxdoc"
---

# mdoc-export-msxdoc(1) - Linux man page

## Name

mdoc export-msxdoc - Convert ***[mdoc](https://linux.die.net/man/5/mdoc)** (5)* XML to Microsoft XML Documentation

## Synopsis

**mdoc export-msxdoc** [OPTION]* DIRECTORIES

## Description

**mdoc export-msxdoc** creates *Microsoft XML Documentation* (as produced by *csc /doc* ) from the ***[mdoc](https://linux.die.net/man/5/mdoc)** (5)* -formatted documentation XML files within *DIRECTORIES* .

## Options

**-o** , **--out** = *FILE*
: 
  The XML file to generate.
  
  If not specified, a set of files matching the *//AssemblyInfo/AssemblyName* values within the documentation will be used.
  
  Use **-** to write to standard output.

**-h** , **-?** , **--help**
: Display a help message and exit.

## Mailing Lists

Visit [http://lists.ximian.com/mailman/listinfo/mono-docs-list](http://lists.ximian.com/mailman/listinfo/mono-docs-list) for details.

## Web Site

Visit [http://www.mono-project.com/mdoc](http://www.mono-project.com/mdoc) for details

## Referenced By

**[mdoc](https://linux.die.net/man/1/mdoc)** (1)