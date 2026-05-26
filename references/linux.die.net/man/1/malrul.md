---
title: "malrul(1): compile Malaga rule file - Linux man page"
source: "https://linux.die.net/man/1/malrul"
---

# malrul(1) - Linux man page

## Name

malrul - compile a Malaga rule file

## Synopsis

**malrul** *symbol-file rule-file*

## Description

Malaga is a development environment for natural-language grammars based on the Left-Associative Grammar formalism. Malaga grammars can be used for automatic morphological and/or syntactic analysis.

The program **malrul** compiles a Malaga rule file. Give it the rule file that is to be translated (suffix **.mor** , **.syn** or **.all** ) and the associated symbol file (suffix **.sym** or **.esym** ) as command-line arguments. The order of the arguments is arbitrary.

See **info Malaga** for details.

## Options

**-h** [ **elp** ]
: Print a help text about **malrul** 's command line arguments and exit.

**-v** [ **ersion** ]
: Print **malrul** 's version number and exit.

## Authors

Malaga has been developed by Bjoern Beutel. Numerous other people distributed to it. This manpage was originally written for the Debian distribution by Antti-Juhani Kaijanaho.

## See Also

***[malaga](https://linux.die.net/man/1/malaga)** (1)* , ***[mallex](https://linux.die.net/man/1/mallex)** (1)* , ***[malmake](https://linux.die.net/man/1/malmake)** (1)* , ***[malshow](https://linux.die.net/man/1/malshow)** (1)* , ***[malsym](https://linux.die.net/man/1/malsym)** (1)*

''Malaga 7, User's and Programmer's Manual''. Available in Debian systems via **info Malaga** , and, if the malaga-doc package is installed, in various formats (DVI, Postscript, PDF, HTML) under */usr/share/doc/malaga-doc/* .