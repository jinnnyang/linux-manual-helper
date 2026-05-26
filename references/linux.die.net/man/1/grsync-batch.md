---
title: "grsync-batch(1): Grsync batch session runner - Linux man page"
source: "https://linux.die.net/man/1/grsync-batch"
---

# grsync-batch(1) - Linux man page

## Name

GRSYNC-BATCH - Grsync batch session runner

## Synopsis

**grsync-batch [-f] [-d] [session_name|file_name]**

## Description

**GRSYNC-BATCH** is a script which can be used to automatize rsync runs using grsync sessions (see man grsync). for example it can be put into crontab for scheduled execution on terminal, and to get the results via email.

## Options

**GRSYNC-BATCH** by default loads the session you specify on the command line from your grsync.ini default configuration file. if you specify the -f option, it will be treated as a file name to load instead. in this case, only one session can be present in the file so there is no need to specify the session. the -d option makes a dry-run, i.e. simulation (run but don't make any changes)

## See Also

**Website** <[http://www.opbyte.it/grsync/](http://www.opbyte.it/grsync/)>, **grsync**

## Author

GRSYNC was written by Piero Orsoni <[info@opbyte.it](mailto:info@opbyte.it)>.

This manual page was written by Piero Orsoni