---
title: mysqldbexport(1) - Linux man page
source: "https://linux.die.net/man/1/mysqldbexport"
---

# mysqldbexport(1) - Linux man page

## Name

MySQL - manual page for MySQL Utilities mysqldbexport version 1.2.1 - MySQL Workbench Distribution 5.2.47

## Synopsis

**mysqldbexport** *--server=user:pass@host:port:socket db1, db2, db3*

## Description

mysqldbexport - export metadata and data from databases

## Options

**--version**
: show program's version number and exit

**--help**
: display a help message and exit

**--server** = *SERVER*
: connection information for the server in the form: <user>[:<password>]@<host>[:<port>][:<socket>] or <login-path>[:<port>][:<socket>].

**-f** FORMAT, **--format** = *FORMAT*
: display the output in either sql (default), grid, tab, csv, or vertical format

**-d** DISPLAY, **--display** = *DISPLAY*
: control the number of columns shown: 'brief' = minimal columns for object creation (default), 'full' = all columns, 'names' = only object names (not valid for **--format** = *sql* )

**-e** EXPORT, **--export** = *EXPORT*
: control the export of either 'data' = only the table data for the tables in the database list, 'definitions' = export only the definitions for the objects in the database list, or 'both' = export the metadata followed by the data (default: export definitions)

**-b** , **--bulk-insert**
: use bulk insert statements for data (default:False)

**-h** , **--no-headers**
: do not display the column headers - ignored for grid format

**--skip-blobs**
: do not export blob data.

**--file-per-table**
: write table data to separate files. Valid only for **--export** = *data* or **--export** = *both* .

**-x** EXCLUDE, **--exclude** = *EXCLUDE*
: exclude one or more objects from the operation using either a specific name (e.g. db1.t1), a LIKE pattern (e.g. db1.t% or db%.%) or a REGEXP search pattern. To use a REGEXP search pattern for all exclusions, you must also specify the **--regexp** option. Repeat the **--exclude** option for multiple exclusions.

**-a** , **--all**
: include all databases

**--skip** = *SKIP_OBJECTS*
: specify objects to skip in the operation in the form of a comma-separated list (no spaces). Valid values = tables, views, triggers, procedures, functions, events, grants, data, create_db

**-v** , **--verbose**
: control how much information is displayed. e.g., **-v** = verbose, **-vv** = more verbose, **-vvv** = debug

**-q** , **--quiet**
: turn off all messages for quiet execution.

**-G** , **--basic-regexp** , **--regexp**
: use 'REGEXP' operator to match pattern. Default is to use 'LIKE'.

**--locking** = *LOCKING*
: choose the lock type for the operation: no-locks = do not use any table locks, lock-all = use table locks but no transaction and no consistent read, snaphot (default): consistent read using a single transaction.

**--rpl-user** = *RPL_USER*
: the user and password for the replication user requirement, in the form: <user>[:<password>] or <login-path>. E.g. rpl:passwd - By default = none

**--rpl** = *RPL_MODE* , **--replication** = *RPL_MODE*
: include replication information. Choices = 'master' = include the CHANGE MASTER command using source server as the master, 'slave' = include the CHANGE MASTER command using the destination server's master information, and 'both' = include 'master' and 'slave' options where applicable.

**--rpl-file** = *RPL_FILE* , **--replication-file** = *RPL_FILE*
: path and file name to place the replication information generated. Valid on if the **--rpl** option is specified.

**--skip-gtid**
: skip creation of GTID_PURGED statements.

**--comment-rpl**
: place the replication statements in comment statements. Valid only with **--rpl** option.

## Copyright

Copyright © 2010, 2013 Oracle and/or its affiliates. All rights reserved. This is a release of dual licensed MySQL Utilities. For the avoidance of doubt, this particular copy of the software is released under the version 2 of the GNU General Public License. MySQL Utilities is brought to you by Oracle.