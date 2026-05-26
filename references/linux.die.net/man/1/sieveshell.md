---
title: "sieveshell(1): remotely change sieve scripts - Linux man page"
source: "https://linux.die.net/man/1/sieveshell"
---

# sieveshell(1) - Linux man page

## Name

sieveshell - remotely manipulate sieve scripts

## Synopsis

sieveshell [ **--user** = *user* ] [ **--authname** = *authname* ] [ **--realm** = *realm* ] [ **--exec** = *script* ] *server* [ **:** *port* ]

sieveshell **--help**

## Description

**sieveshell** allows users to manipulate their scripts on a remote server. It works via MANAGESIEVE , a work in progress.

The following commands are recognized:

: 
  **list** list scripts on server.
  
  **put** <filename> upload script to server.
  
  **get** <name> [<filename>] get script. if no filename display to stdout
  
  **delete** <name> delete script.
  
  **activate** <name> activate script.
  
  **deactivate** deactivate all scripts.

## Options

**-u** *user* , **--user** = *user*

: The authorization name to request; by default, derived from the authentication credentials.

**-a** *authname* , **--authname** = *authname*
: The user to use for authentication (defaults to current user).

**-r** *realm* , **--realm** = *realm*
: The realm to attempt authentication in.

**-e** *script* , **--exec** = *script*
: Instead of working interactively, run commands from *script* , and exit when done.

## References

[ MANAGESIEVE ] Martin, T.; "A Protocol for Remotely Managing Sieve Scripts", draft-ietf-managesieve-03.txt, Mirapoint, Inc.; May 2001, work in progress.

## Author

Tim Martin <[tmartin@mirapoint.com](mailto:tmartin@mirapoint.com)>, and the rest of the Cyrus team <[cyrus-bugs@andrew.cmu.edu](mailto:cyrus-bugs@andrew.cmu.edu)>.