---
title: malaga(1) - Linux man page
source: "https://linux.die.net/man/1/malaga"
---

# malaga(1) - Linux man page

## Name

malaga - natural-language word and sentence analysis

## Synopsis

**malaga** [ **-morphology** | **-syntax** ] [ **-quoted** ] [ **-input** *input* ] *project-file*

## Description

Malaga is a development environment for natural-language grammars based on the Left-Associative Grammar formalism. Malaga grammars can be used for automatic morphological and/or syntactic analysis.

The program **malaga** is Malaga's user interface for analysing word forms and sentences, displaying the results and finding bugs in a grammar.

**malaga** requires the name of a language-dependent *project-file* as a command-line argument.

If no command line options are given, **malaga** starts in interactive mode, and you can enter commands. If you are not sure about the name of a command, use the command **help** to get an overview of all **malaga** commands.

If you want to quit **malaga** , enter the command **quit** .

See **info Malaga** for details.

## Options

**-h** [ **elp** ]
: Print a help text about **malaga** 's command line arguments and exit.

**-i** [ **nput** ] *input*
: Analyse a single word or sentence given as command line argument (only valid in morphology or syntax mode).

**-m** [ **orphology** ]
: Start **malaga** in morphology mode. In this mode word forms are read in from the standard input stream and analysed (one word form per line). The analysis result are written to the standard output stream.

**-q** [ **uoted** ]
: The input lines to be analysed are quoted (only valid in morphology or syntax mode).

**-s** [ **yntax** ]
: Start **malaga** in syntax mode. In this mode sentences are read in from the standard input stream and analysed (one sentence per line). The analysis result is written to the standard output stream.

**-v** [ **ersion** ]
: Print **malaga** 's version number and exit.

## Authors

Malaga was written by Bjoern Beutel. Numerous other people distributed to Malaga. This manpage was originally written for the Debian distribution by Antti-Juhani Kaijanaho.

## See Also

***[mallex](https://linux.die.net/man/1/mallex)** (1)* , ***[malmake](https://linux.die.net/man/1/malmake)** (1)* , ***[malrul](https://linux.die.net/man/1/malrul)** (1)* , ***[malshow](https://linux.die.net/man/1/malshow)** (1)* , ***[malsym](https://linux.die.net/man/1/malsym)** (1)*

''Malaga 7, User's and Programmer's Manual''. Available in Debian systems via **info Malaga** , and, if the malaga-doc package is installed, in various formats (DVI, Postscript, PDF, HTML) under */usr/share/doc/malaga-doc/* .