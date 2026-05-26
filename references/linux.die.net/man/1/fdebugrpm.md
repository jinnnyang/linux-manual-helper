---
title: fdebugrpm(1) - Linux man page
source: "https://linux.die.net/man/1/fdebugrpm"
---

# fdebugrpm(1) - Linux man page

## Name

fdebugrpm - Installs missing debuginfo packages as returned by utility, fdebuginfo

## Synopsis

**fdebugrpm.sh** [ **--console** *LOG=LEVEL,...* ] [ **--log** *LOG=LEVEL,...* ] *pids* ...

## Description

**fdebugrpm** Installs missing debuginfo packages as returned by utility, fdebuginfo

fdebugrpm is a bash script that runs the utility fdebuginfo and allows the user to install the missing debuginfo packages. User needs to be in the sudoers list for succesful install.

**--console** *LOG=LEVEL,...*
: Enable logging to the console and at the specified log level. The log level can be: [ OFF | SEVERE | WARNING | INFO | CONFIG | FINE | FINER | FINEST].

**--log** *LOG=LEVEL,...*
: Specify the file logging level. The log level can be: [ OFF | SEVERE | WARNING | INFO | CONFIG | FINE | FINER | FINEST].

## Example

fstack pid [...]

## See Also

**[fdebuginfo](https://linux.die.net/man/1/fdebuginfo)** (1)

## Bugs

Report bugs to [http://sources.redhat.com/fdebugrpm/](http://sources.redhat.com/fdebugrpm/) : *http:/sources.redhat.com/fdebugrpm* .