---
title: "afick-tk(1): graphical interface for afick - Linux man page"
source: "https://linux.die.net/man/1/afick-tk"
---

# afick-tk(1) - Linux man page

## Name

afick-tk - a graphical interface for afick (Another File Integrity Checker)

## Description

afick-tk is designed to help to use afick for people who prefer graphical interfaces.  
Graphical reports such "tree-view" may help to have a quick overview.

## Synopsis

afick-tk [ *option* ]

## Options

afick-tk use posix syntaxe, with long (--), short (-), and negative (--no) options.

**--config_file|-c** < *configfile* >
: read the configuration in < *configfile* >.

**--full_newdel|-f,(--nofull_newdel)**
: (do not) report full information on new and deleted directories, default is no

**--help|-h**
: Output help information and exit.

**--missing_files|-m,(--nomissing_files)**
: (do not) warn about files declared in config files which does not exists, default is no

**--running_files|-r,(--norunning_files)**
: (do not) warn about "running" files : modified since program begin, default is no

**--dead_symlinks|-s,(--nodead_symlinks)**
: (do not) warn about dead symlinks, default is no

**--timing|-t,(--notiming)**
: (do not) Print timing statistics , default is no

**--version|-V**
: Output version information and exit.

**--verbose|-v,(--noverbose)**
: (not in) verbose mode, default is no

## Screen

the interface is composed from

a range of menu buttons :  
-------------------------------

File menu
: - save : save output screen to a local file  
  - load : display a saved outpout in outpout screen  
  - history : open history file  
  - exit : to quit this interface

Action menu
: - init : to create the database  
  - update : compare and update the database  
  - compare : compare the files with the database  
  - print : print database content

Analysis menu
: - tree-view : display the change in a tree view

Help menu
: - help : this page  
  - about : legal informations  
  - wizard : how to use afick  
  - bind keys : summary of all keyboards

you then have the "changes section" :  
-------------------------------------  
to display the results

then the "warnings section" :  
-----------------------------  
to display errors and warnings

then the "progress section" :  
-----------------------------  
useful to follow the disk scan

then the "configuration section" : ----------------------------------

with a range of radio-buttons : verbose, missing_files, dead_symlinks, full_newdel, corresponding to the program options.
: this flags overload config file options

with a line for configuration file
: allow to select and edit/view the afick configuration file

## Notes

this program only use perl, its standard modules and the perl/Tk module.

## See Also

***[afick](https://linux.die.net/man/1/afick)** (1)* for afick program

***[afick.conf](https://linux.die.net/man/5/afick.conf)** (5)* for configuration file

## Copyright

Copyright © 2002,2003,2004 Eric Gerbier All rights reserved.

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.

## Authors

Eric Gerbier

you can report any bug or suggest to <[gerbier@users.sourceforge.net](mailto:gerbier@users.sourceforge.net)>