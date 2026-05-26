---
title: mysqlprocgrep(1) - Linux man page
source: "https://linux.die.net/man/1/mysqlprocgrep"
---

# mysqlprocgrep(1) - Linux man page

## Name

MySQL - manual page for MySQL Utilities mysqlprocgrep version 1.2.1 - MySQL Workbench Distribution 5.2.47

## Synopsis

**mysqlprocgrep** *--server=user:pass@host:port:socket* [ *options* ]

## Description

mysqlprocgrep - search process information

## Options

**--version**
: show program's version number and exit

**--help**
: display a help message and exit

**--server** = *SERVER*
: connection information for the server in the form: <user>[:<password>]@<host>[:<port>][:<socket>] or <login-path>[:<port>][:<socket>].

**-G** , **--basic-regexp** , **--regexp**
: use 'REGEXP' operator to match pattern. Default is to use 'LIKE'.

**-Q** , **--print-sql** , **--sql**
: print the statement instead of sending it to the server. If a kill option is submitted, a procedure will be generated containing the code for executing the kill.

**--sql-body**
: only print the body of the procedure.

**--kill-connection**
: kill all matching connections.

**--kill-query**
: kill query for all matching processes.

**--print**
: print all matching processes.

**-f** FORMAT, **--format** = *FORMAT*
: display the output in either grid (default), tab, csv, or vertical format

**-v** , **--verbose**
: control how much information is displayed. e.g., **-v** = verbose, **-vv** = more verbose, **-vvv** = debug

**--match-user** = *PATTERN*
: match the 'USER' column of the PROCESSLIST table

**--match-host** = *PATTERN*
: match the 'HOST' column of the PROCESSLIST table

**--match-db** = *PATTERN*
: match the 'DB' column of the PROCESSLIST table

**--match-command** = *PATTERN*
: match the 'COMMAND' column of the PROCESSLIST table

**--match-info** = *PATTERN*
: match the 'INFO' column of the PROCESSLIST table

**--match-state** = *PATTERN*
: match the 'STATE' column of the PROCESSLIST table

**--age** = *AGE*
: show only processes that have been in the current state more than a given time

## Copyright

Copyright © 2010, 2013 Oracle and/or its affiliates. All rights reserved. This is a release of dual licensed MySQL Utilities. For the avoidance of doubt, this particular copy of the software is released under the version 2 of the GNU General Public License. MySQL Utilities is brought to you by Oracle.