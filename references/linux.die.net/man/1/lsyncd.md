---
title: lsyncd(1) - Linux man page
source: "https://linux.die.net/man/1/lsyncd"
---

# lsyncd(1) - Linux man page

## Name

lsyncd - a daemon to continuously synchronize directory trees

## Synopsis

config file

: **lsyncd** [ *OPTIONS* ] *CONFIG-FILE*

default rsync behaviour
: **lsyncd** [ *OPTIONS* ] -rsync *SOURCEDIR TARGET* ...

default rync+ssh behaviour (moves and deletes through ssh)
: **lsyncd** [ *OPTIONS* ] -rsyncssh *SOURCEDIR TARGETHOST TARGETDIR* ...

default direct behaviour (local file operations/rsync)
: **lsyncd** [ *OPTIONS* ] -direct *SOURCEDIR TARGETDIR* ...

## Description

**Lsyncd** (1) watches local directory trees through an event monitor interface (inotify, fsevents). It aggregates and combines events for a few seconds and then spawns one or more processes to synchronize the changes. By default this is **[rsync](https://linux.die.net/man/1/rsync)** (1). Lsyncd is thus a light-weight asynchronous live mirror solution that is comparatively easy to install not requiring new filesystems or blockdevices and does not hamper local filesystem performance.

Rsync+ssh is an advanced action configuration that uses a **[ssh](https://linux.die.net/man/1/ssh)** (1) to act file and directory moves directly on the target instead of retransmitting the move destination over the wire.

Fine-grained customization can be achieved through the CONFIG-FILE. Custom action configs can even be written from scratch in cascading layers ranging from shell scripts to code written in the **[lua](https://linux.die.net/man/1/lua)** (1) language. This way simplicity can be balanced with powerfulness. See the online manual for details on the CONFIG-FILE [http://code.google.com/p/lsyncd/wiki/Lsyncd20Manual](http://code.google.com/p/lsyncd/wiki/Lsyncd20Manual)

Note that under normal configuration Lsyncd will delete pre-existing files in the target directories that are not present in the respective source directory.

## Options

**-delay** *SECS*

: Overrides the default delay times.

**-help**
: Show a help message.

**-insist**
: Continues startup even if a startup rsync cannot connect.

**-log** *LEVEL*
: Controls which kind of events are logged. By default Lsyncd logs *Normal* and *Error* Messages. **-log scarce** will make Lsyncd log Error messages only. **-log all** will log all debug messages.

**-log** *Category*
: Turns on a specific debug message. E.g. **-log Exec** will log all processes as they are spawned.

**-nodaemon**
: Lsyncd will not detach from the invoker and log as well to stdout/err.

**-pidfile** *FILE*
: Lsyncd will write its process ID in *FILE* .

**-runner** *FILE*
: Makes the Lsyncd core load the part of Lsyncd written in Lua from *FILE* .

**-version**
: Writes version information and exits.

## Exit Status

**0**

: Terminated on a TERM **[signal](https://linux.die.net/man/7/signal)** (7)

**-1**
: Failure (syntax, unrecoverable error condition, internal failure)

## See Also

Online Manual: [http://code.google.com/p/lsyncd/wiki/Lsyncd2](http://code.google.com/p/lsyncd/wiki/Lsyncd2)

## Version

This man page is for **lsyncd** (1) version 2.0.7

## Author

Axel Kittenberger, <[axkibe@gmail.com](mailto:axkibe@gmail.com)> 2010-2012

## Copying

Copyright © 2010-2012 Axel Kittenberger. Free use of this software is granted under the terms of the GNU General Public License (GPL) version 2, or any later version. Free redistrubition of this Documentation (/doc directory) is granted under the terms of the Creative Commons 3.0 Attribution License (CC-3.0-BY).