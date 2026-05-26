---
title: "malshow(1): Malaga's results/debugging state - Linux man page"
source: "https://linux.die.net/man/1/malshow"
---

# malshow(1) - Linux man page

## Name

malshow - show Malaga's results and/or debugging state

## Synopsis

**malshow**

## Description

Malaga is a development environment for natural-language grammars based on the Left-Associative Grammar formalism. Malaga grammars can be used for automatic morphological and/or syntactic analysis.

The program **malshow** is usually called by ***[malaga](https://linux.die.net/man/1/malaga)** (1)* or ***[mallex](https://linux.die.net/man/1/mallex)** (1)* . It's a GUI to display their results and/or debugging states. **malshow** reads the data to display from standard input.

See **info Malaga** for details.

## Options

**-h** [ **elp** ]
: Print a help text about **malshow** 's command line arguments and exit.

**-v** [ **ersion** ]
: Print **malshow** 's version number and exit.

## Authors

Malaga has been developed by Bjoern Beutel. Numerous other people distributed to it. This manpage was originally written for the Debian distribution by Antti-Juhani Kaijanaho.

## See Also

***[malaga](https://linux.die.net/man/1/malaga)** (1)* , ***[mallex](https://linux.die.net/man/1/mallex)** (1)* , ***[malmake](https://linux.die.net/man/1/malmake)** (1)* , ***[malrul](https://linux.die.net/man/1/malrul)** (1)* , ***[malsym](https://linux.die.net/man/1/malsym)** (1)*

''Malaga 7, User's and Programmer's Manual''. Available in Debian systems via **info Malaga** , and, if the malaga-doc package is installed, in various formats (DVI, Postscript, PDF, HTML) under */usr/share/doc/malaga-doc/* .