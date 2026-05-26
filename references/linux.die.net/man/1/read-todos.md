---
title: read-todos(1) - Linux man page
source: "https://linux.die.net/man/1/read-todos"
---

# read-todos(1) - Linux man page

## Name

**read-todos** - Syncronize your Palm ToDo application's database with your desktop machine.

## Synopsis

**read-todos** [ **-p** < *port* >] [ *options* ]

## Description

**read-todos** will read the ToDo database on the Palm handheld, or read the ToDoDB.pdb file directly from disk on your desktop machine, and print the contents to STDOUT (generally "The Screen[tm]").

## Options

**-p** , **--port** < *port* >
: Use device file < *port* > to communicate with the Palm handheld device. If this is not specified, will look for the *$PILOTPORT* environment variable. If both are not found or supplied, **install-expenses** will fall back to /dev/pilot.

**-h** , **--help**
: Display the help synopsis for **read-todos** .

**-v** , **--version**
: Display version of **read-todos** .

**-f** , **--file** [ *filename* ] ..
: Read the ToDoDB.pdb file from disk and dump the contents to STDOUT.

## Usage

Connect to a target Palm handheld and read the ToDo database, or read the ToDoDB.pdb file from disk and print the entries found to STDOUT.

By default, the contents of your Palm's ToDo database will be written to standard output in a simple text output format.

If you supply the -f <file> argument, while omitting the -p <port> argument, and pass it in the filename of a Palm ToDoDB.pdb-format file, the entries in the ToDo database file will be written to STDOUT.

If you supply the -p <port> argument, while omitting the -f <file> argument, the ToDo database on your Palm will be read and sent to STDOUT in the same basic text format.

## Examples

Read the on-Palm ToDo database, and dump to STDOUT

**read-todos -p** /dev/pilot

Read the ToDoDB.pdb file on disk, and dump to STDOUT

**read-todos -f** ToDoDB.pdb

## Bugs

**KNOWN BUGS**

**read-todos** has no known bugs at this time.

**REPORTING BUGS**

Report bugs at [http://bugs.pilot-link.org/](http://bugs.pilot-link.org/)

## Author

**read-todos** was originally written by Kenneth Albanowski

## See Also

***[install-todo](https://linux.die.net/man/1/install-todo)** (1)* , ***install-todos** (2)* , ***[pilot-link](https://linux.die.net/man/7/pilot-link)** (7)*