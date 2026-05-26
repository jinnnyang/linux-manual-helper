---
title: cvsversion(1) - Linux man page
source: "https://linux.die.net/man/1/cvsversion"
---

# cvsversion(1) - Linux man page

## Name

cvsversion -- Displays version of the file passed as argument.

## Synopsis

```
cvsversion <file>
```

## Description

cvsversion displays the version in CVS of a file, as known by the local checked out directory. No connection is required to the CVS server. It can be used in other scripts, or simply to ask for diffs using

cvs diff -r <version> [-r <version>] <file>

## Examples

```
cd baseline/kdelibs ; cvsversion configure.in
cvsversion baseline/kdelibs/configure.in
```

## Author

David Faure <[faure@kde.org](mailto:faure@kde.org)>