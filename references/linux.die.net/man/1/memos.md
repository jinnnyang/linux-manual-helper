---
title: memos(1) - Linux man page
source: "https://linux.die.net/man/1/memos"
---

# memos(1) - Linux man page

## Name

**memos** - Read or Write Memopad entries to STDOUT or files.

## Synopsis

**memos** [ **-p** < *port* >] [ **-V** ] [ *options* ]

## Description

**memos** is used to read your Palm Memos database and read/write the entries to STDOUT, or to individual files on disk, in a directory you specify, one memo per file in that named directory.

## Options

**-p** , **--port** < *port* >
: 
  Use device file < *port* > to communicate with the Palm handheld. If this is not specified, will look for the *$PILOTPORT* environment variable. If both are not found or supplied, **install-expenses** will fall back to /dev/pilot.

**-h** , **--help**
: Display the help synopsis for **memos** .

**-v** , **--version**
: Display version of **memos** .

**-V** , **--verbose**
: Verbose, with -d, print each filename when written to disk.

**-d** , **--delete**
: Delete memo named by number < *num* >.

**-f** , **--file** [ *file* ] ..
: Use <file> as input file (instead of MemoDB.pdb).

**-s** , **--save** < *dir* >
: Save memos in <dir> instead of writing to STDOUT.

**-c** , **--category** < *cat* >
: Only create memos in this category.

**-r** , **--regex** [ *regex* ]
: Select memos saved by regular expression on the title.

## Usage

Connect to a target Palm handheld and read/write to/from the Memo application database (MemoDB.pdb).

## Bugs

**KNOWN BUGS**

**memos** has no known bugs at this time.

**REPORTING BUGS**

Report bugs at [http://bugs.pilot-link.org/](http://bugs.pilot-link.org/)

## Author

**memos** was written by Kenneth Albanowski.b

## See Also

***[install-memo](https://linux.die.net/man/1/install-memo)** (1)* , ***[pilot-link](https://linux.die.net/man/7/pilot-link)** (7)*

## Referenced By

**[pilot-install-memo](https://linux.die.net/man/1/pilot-install-memo)** (1)