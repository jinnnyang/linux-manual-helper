---
title: "frysk-fc-match(1): match available fonts - Linux man page"
source: "https://linux.die.net/man/1/frysk-fc-match"
---

# frysk-fc-match(1) - Linux man page

## Name

fc-match - match available fonts

## Synopsis

**fc-match** [ **-svV?** ] [ **--sort** ] [ **--verbose** ] [ **--version** ] [ **--help** ] [ ***font-pattern*** ]

## Description

**fc-match** matches font-pattern (empty pattern by default) using the normal fontconfig matching rules to find the best font available. If --sort is given, the sorted list of best matching fonts is displayed. With --verbose, the whole font pattern for each match is printed, otherwise only the file, family and style are printed..

## Options

This program follows the usual GNU command line syntax, with long options starting with two dashes ('-'). A summary of options is included below.

**-v --verbose**
: Print whole font pattern for each match.

**-? --help**
: Show summary of options.

**-V --version**
: Show version of the program and exit.

**-s --sort**
: Displays sorted list of best matching fonts.

***font-pattern***
: Displays fonts matching *font-pattern* (uses empty pattern by default).

## See Also

***fc-list** (1)* .

The fontconfig user's guide, in HTML format: */usr/share/doc/fontconfig/fontconfig-user.html* .

## Author

This manual page was updated by Patrick Lam <[plam@csail.mit.edu](mailto:plam@csail.mit.edu)>.