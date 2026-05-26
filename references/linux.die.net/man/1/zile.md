---
title: "zile(1): Zile Is Lossy Emacs - Linux man page"
source: "https://linux.die.net/man/1/zile"
---

# zile(1) - Linux man page

## Name

Zile - Zile Is Lossy Emacs

## Synopsis

**zile** [ *OPTION-OR-FILENAME* ]...

## Description

Zile is a lightweight Emacs clone that provides a subset of Emacs's functionality suitable for basic editing.

Run Zile, the lightweight Emacs clone.

Initialization options:

**--no-init-file** , **-q**
: do not load ~/.zile

**--funcall** , **-f** FUNC
: call Zile Lisp function FUNC with no arguments

**--load** , **-l** FILE
: load Zile Lisp FILE using the load function

**--help**
: display this help message and exit

**--version**
: display version information and exit

Action options:

FILE
: visit FILE using find-file

+LINE FILE
: visit FILE using find-file, then go to line LINE

Exit status is 0 if OK, 1 if it cannot start up, for example because of an invalid command-line argument, and 2 if it crashes or runs out of memory.

## Files

~/.zile -- user's Zile init file

/usr/share/zile/dotzile-extra.el -- which contains some useful code for the init file.

## Author

Zile was written by Sandro Sigala, David A. Capello and Reuben Thomas. The Lisp interpreter is based on code by Scott Lawrence.

## Reporting Bugs

Report bugs to [bug-zile@gnu.org](mailto:bug-zile@gnu.org).

## Copyright

Copyright © 2010 Free Software Foundation, Inc. GNU Zile comes with ABSOLUTELY NO WARRANTY. You may redistribute copies of Zile under the terms of the GNU General Public License. For more information about these matters, see the file named COPYING.

## See Also

***[emacs](https://linux.die.net/man/1/emacs)** (1)*