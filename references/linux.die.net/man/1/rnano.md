---
title: rnano(1) - Linux man page
source: "https://linux.die.net/man/1/rnano"
---

# rnano(1) - Linux man page

## Name

rnano - Restricted mode for Nano's ANOther editor,

an enhanced free Pico clone

## Synopsis

**rnano** *[OPTIONS] [[+LINE,COLUMN] FILE]...*

## Description

This manual page briefly documents the **rnano** command.

**nano** is a small, free and friendly editor which aims to replace Pico, the default editor included in the non-free Pine package. Rather than just copying Pico's look and feel, **nano** also implements some missing (or disabled by default) features in Pico, such as "search and replace" and "go to line and column number".

**rnano** is a restricted version of **nano** , which only edits specific files and doesn't allow the user access to the filesystem or a command shell.

In restricted mode, **nano** will *not* :

[bu]
: read or write to any file not specified on the command line;

[bu]
: read any nanorc files;

[bu]
: allow suspending;

[bu]
: allow a file to be appended to, prepended to, or saved under a different name;

[bu]
: use backup files or spell checking.

## Options

**+ *LINE* , *COLUMN***
: Places cursor at line number *LINE* and column number *COLUMN* (at least one of which must be specified) on startup, instead of the default of line 1, column 1.

**-?**
: Same as **-h (--help)** .

**-h (--help)**
: Show a summary of command line options and exit.

**-V (--version)**
: Show the current version number and exit.

See the ***[nano](https://linux.die.net/man/1/nano)** (1)* manpage for the complete documentation of **nano** .

## Bugs

Please send any comments or bug reports to **[nano@nano-editor.org](mailto:nano@nano-editor.org)** .

The **nano** mailing list is available from **[nano-devel@gnu.org](mailto:nano-devel@gnu.org)** .

To subscribe, email to **[nano-devel-request@gnu.org](mailto:nano-devel-request@gnu.org)** with a subject of "subscribe".

## Homepage

[http://www.nano-editor.org/](http://www.nano-editor.org/)

## Author

Chris Allegretta <[chrisa@asty.org](mailto:chrisa@asty.org)>, et al (see AUTHORS for details). This manual page was originally written by Thijs Kinkhorst <[thijs@kinkhorst.com](mailto:thijs@kinkhorst.com)>, for the Debian system (but may be used by others).