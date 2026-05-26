---
title: "serve-branches(1): run loggerhead server - Linux man page"
source: "https://linux.die.net/man/1/serve-branches"
---

# serve-branches(1) - Linux man page

## Name

loggerhead - run a loggerhead server

## Synopsis

**serve-branches** [ *options* ] *<path>*

## Description

Loggerhead is a web viewer for projects in bazaar. It can be used to navigate a branch history, annotate files, view patches, perform searches, etc. It's heavily based on bazaar-webserve, which is itself based on hgweb for Mercurial.

The serve-branches command runs a standalone loggerhead server in the foreground.

## Options

**-h** , **--help**
: show this help message and exit

**--user-dirs**
: Serve user directories as ~user.

**--trunk-dir** = *DIR*
: The directory that contains the trunk branches.

**--port**
: Port Loggerhead should listen on (defaults to 8080).

**--host**
: Host Loggerhead should listen on.

**--prefix**
: Specify host prefix.

**--reload**
: Restarts the application when changing python files. Only used for development purposes.

**--log-folder** = *LOG_FOLDER*
: The directory to place log files

**--version**
: Print the software version and exit.

## License

GNU GPLv2 or later.

## See Also

[https://launchpad.net/loggerhead](https://launchpad.net/loggerhead)