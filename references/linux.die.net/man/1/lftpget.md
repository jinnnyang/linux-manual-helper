---
title: "lftpget(1): file with lftp - Linux man page"
source: "https://linux.die.net/man/1/lftpget"
---

# lftpget(1) - Linux man page

## Name

lftpget - get a file with ***[lftp](https://linux.die.net/man/1/lftp)** (1)*

## Synopsis

**lftpget** [-c] [-d] [-v] *URL* [URL...]

## Description

This manual page documents briefly the **lftpget** command.

**lftpget** is a shell script for downloading by URL, it calls 'lftp -c'. It supports the same set of protocols as lftp does, including ftp, *http,* fish, sftp.

## Options

**-c**
: Continue a previous download.

**-d**
: Debug output.

**-v**
: Verbose messages.

## See Also

***[lftp](https://linux.die.net/man/1/lftp)** (1)* , ***[wget](https://linux.die.net/man/1/wget)** (1)* .

## Author

**lftpget** is Copyright © 1999-2000 Alexander V. Lukyanov <[lav@yars.free.net](mailto:lav@yars.free.net)>.

This manual page was initially written by Francois Wendling <[frwendling@free.fr](mailto:frwendling@free.fr)> and later updated by Alexander V. Lukyanov.