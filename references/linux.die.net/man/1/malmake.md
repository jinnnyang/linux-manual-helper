---
title: "malmake(1): compile Malaga project - Linux man page"
source: "https://linux.die.net/man/1/malmake"
---

# malmake(1) - Linux man page

## Name

malmake - compile a Malaga project

## Synopsis

**malmake** [ **-new** ] *project-file*

## Description

Malaga is a development environment for natural-language grammars based on the Left-Associative Grammar formalism. Malaga grammars can be used for automatic morphological and/or syntactic analysis.

The program **malmake** reads a project file, checks if all grammar files needed do exist, and translates all grammar files that have not yet been translated or whose source files have changed since they have been translated. It calls the programs ***[malsym](https://linux.die.net/man/1/malsym)** (1)* , ***[mallex](https://linux.die.net/man/1/mallex)** (1)* and ***[malrul](https://linux.die.net/man/1/malrul)** (1)* if needed. It is in essence a ***[make](https://linux.die.net/man/1/make)** (1)* for the Malaga programming language.

See **info Malaga** for details.

## Options

**-h** [ **elp** ]
: Print a help text about **malmake** 's command line arguments and exit.

**-n** [ **ew** ]
: (Re)compile all files, even if their sources have not changed meanwhile.

**-v** [ **ersion** ]
: Print **malmake** 's version number and exit.

## Authors

Malaga has been developed by Bjoern Beutel. Numerous other people distributed to it. This manpage was originally written for the Debian distribution by Antti-Juhani Kaijanaho.

## See Also

***[malaga](https://linux.die.net/man/1/malaga)** (1)* , ***[mallex](https://linux.die.net/man/1/mallex)** (1)* , ***[malrul](https://linux.die.net/man/1/malrul)** (1)* , ***[malshow](https://linux.die.net/man/1/malshow)** (1)* , ***[malsym](https://linux.die.net/man/1/malsym)** (1)*

''Malaga 7, User's and Programmer's Manual''. Available in Debian systems via **info Malaga** , and, if the malaga-doc package is installed, in various formats (DVI, Postscript, PDF, HTML) under */usr/share/doc/malaga-doc/* .