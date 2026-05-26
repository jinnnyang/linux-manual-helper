---
title: "regtree(1): Text-mode registry viewer - Linux man page"
source: "https://linux.die.net/man/1/regtree"
---

# regtree(1) - Linux man page

## Name

regtree - Text-mode registry viewer

## Synopsis

**regtree** [--help] [--backend=BACKEND] [--fullpath] [--no-values] [--credentials=CREDENTIALS] [location]

## Description

The regtree utility prints out all the contents of a Windows registry file. Subkeys are printed with one level more indentation than their parents.

## Options

--help

: Show list of available options.

--backend BACKEND
: Name of backend to load. Possible values are: creg, regf, dir and rpc. The default is *dir* .

--credentials=CREDENTIALS
: Credentials to use, if any. Password should be separated from user name by a percent sign.

--fullpath
: Print the full path to each key instead of only its name.

--no-values
: Don't print values, just keys.

## Version

This man page is correct for version 4.0 of the Samba suite.

## See Also

gregedit, regshell, regdiff, regpatch, samba

## Author

This utility is part of the **Samba** [1] suite, which is developed by the global **Samba Team** [2] .

This manpage and regtree were written by Jelmer Vernooij.

## Notes

1.

Samba
: [http://www.samba.org/](http://www.samba.org/)

2.

Samba Team
: [http://www.samba.org/samba/team/](http://www.samba.org/samba/team/)