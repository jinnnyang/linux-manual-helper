---
title: "nemiver(1): graphical debugger for GNOME - Linux man page"
source: "https://linux.die.net/man/1/nemiver"
---

# nemiver(1) - Linux man page

## Name

nemiver - graphical debugger for GNOME

## Synopsis

**nemiver** [ *options* ] *[<prog-to-debug> [prog-args]]*

## Description

This manual page documents briefly the **nemiver** command.

**nemiver** is a standalone graphical debugger that integrates well in the GNOME desktop environment. It currently features a backend which uses the well known GNU Debugger gdb to debug C/C++ programs.

## Options

These programs follow the usual GNU command line syntax, with long options starting with two dashes ('-'). A summary of options is included below.

**-?, --help**
: Show help options.

**-v, --version**
: Show version of program.

**--env= var0=val0 var1=val1 var2=val2 ...**
: Display the value of an expression.

**--attach=** *<pid|process_name>*
: Attach to a process.

**--listsessions**
: List the saved debugging sessions.

**--purgesessions**
: Erase the saved debugging sessions.

**--executesession=** *N*
: Debug the program that was of session number *N*

**--log-domains=** *DOMAINS*
: Enable logging domains *DOMAINS*

**--logdebuggeroutput**
: Log the debugger output.

## Bugs

If you find a bug, please report it at [http://bugzilla.gnome.org/enter_bug.cgi?product=nemiver](http://bugzilla.gnome.org/enter_bug.cgi?product=nemiver).

## Author

nemiver was written by Dodji Seketeli <[dodji@gnome.org](mailto:dodji@gnome.org)> and Jonathon Jongsma <[jjongsma@gnome.org](mailto:jjongsma@gnome.org)>.

This manual page was written by Luca Bruno <[lucab@debian.org](mailto:lucab@debian.org)>, for the Debian project (but may be used by others).