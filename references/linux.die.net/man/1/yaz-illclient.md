---
title: "yaz-illclient(1): ILL client - Linux man page"
source: "https://linux.die.net/man/1/yaz-illclient"
---

# yaz-illclient(1) - Linux man page

## Name

yaz-illclient - ILL client

## Synopsis

**yaz-illclient** [ **-f** *filename* ] [ **-v** *loglevel* ] [ **-D** *name=value* ...] [ **-o** ] [ **-u** *user* ] [ **-p** *password* ] [ **-V** ] [server-addr]

## Description

**yaz-illclient** is an client which sends an ISO ILL request to a remote server and decodes the response from it. Exactly one server address ( *server-addr* ) must be specified.

## Options

-f *filename* ]

: Specify filename.

-v *loglevel* ]
: Specify the log level

-D *name=value* ]
: Defines name & value pair.

-o
: Enable OCLC authentication.

-u *user* ]
: Specify user.

-p *password* ]
: Specify password.

-V
: Show yaz-illclient version.

## Examples

None yet.

## Files

None yet.

## See Also

**[yaz](https://linux.die.net/man/7/yaz)** (7)