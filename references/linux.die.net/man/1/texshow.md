---
title: "texshow(1): ConTeXt command/parameter reference - Linux man page"
source: "https://linux.die.net/man/1/texshow"
---

# texshow(1) - Linux man page

## Name

texshow - ConTeXt command and parameter reference

## Synopsis

**texshow** [ *OPTION* ] [ *COMMAND* ] [ *LANGUAGE* ]

## Description

**texshow** uses ***[perl](https://linux.die.net/man/1/perl)** (1)* and PerlTk (see ***Tk** (3pm)* ) to show a overview of the commands and parameters of those. In the Tk window you can search for a command and by switching the interface, you can see the equivalent in another interface language.

*COMMAND* is a **ConTeXt** command to search for in the database. Note that Plain TeX commands are not (yet) in this database although they can be used in **ConTeXt** source files.

*LANGUAGE* can be one of **cz** (Czech), **de** (German), **en** (US-English) or **nl** (Dutch). The default language is Dutch.

You can also set the interface language with the **--interface** switch.

## Options

**--help**
: Print a brief syntax summary

**--interface=** *LANGUAGE*
: Primary interface language. See DESCRIPTION for *LANGUAGE* options.

## Files

*TEXMF/context/perltk/cont_mis.pm*
: Perl module for formatting data

*TEXMF/context/perltk/cont_set.pm*
: Perl module for defining and constructing Tk interface

*TEXMF/context/data/cont-* XX.tws
: The database file. At this writing, *XX* can be one of **cz** (Czech), **de** (German), **en** (English), **it** (Italian), or **nl** (Dutch). Which file is used is determined by the *LANGUAGE* specified on the command line.

## See Also

***[texexec](https://linux.die.net/man/1/texexec)** (1)* , ***[texutil](https://linux.die.net/man/1/texutil)** (1)* , ***[pdfetex](https://linux.die.net/man/1/pdfetex)** (1)* , ***[pdftex](https://linux.die.net/man/1/pdftex)** (1)* .

Web page: <[http://www.pragma-ade.com/](http://www.pragma-ade.com/)>

## Author

**texshow** was written by Hans Hagen <[pragma@wxs.nl](mailto:pragma@wxs.nl)>.

This manpage was written by Tobias Burnus <[burnus@gmx.de](mailto:burnus@gmx.de)> and C.M. Connelly <[c@eskimo.com](mailto:c@eskimo.com)>.

**texshow** is part of **TeXWork** and **ConTeXt** and is available from <[http://www.pragma-ade.com/pragma-ade/](http://www.pragma-ade.com/pragma-ade/)>.

## Referenced By

**[texfont](https://linux.die.net/man/1/texfont)** (1)