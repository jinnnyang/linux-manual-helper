---
title: "tabootv(1): run taboot release script - Linux man pagetemu"
source: "https://linux.die.net/man/1/tabootv"
---

# tabootv(1) - Linux man page

## Name

taboot - run a taboot release script

## Synopsis

taboot [-h] [-V] [-v] [-n | -p] [-s | -o] [-L [LOGFILE]] [-C CONCURRENCY] [-E] [FILE [FILE ...]]

## Description

Taboot is a tool written for scripting and automating the task of performing software releases in a large-scale infrastructure. Release scripts are written using YAML syntax.

## Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEA4ipC0piUZ7OhLlh7cLIw&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

**FILE**

: Release file in YAML format. Instructions are read from stdin if *FILE* is *-* or not given. Multiple *FILE* s can be given.

**-h** , **--help**
: Show this help message and exit.

**-V** , **--version**
: Show program's version number and exit.

**-v** , **--verbose**
: Increase verbosity. Give up to twice.

**-n** , **--checkonly**
: Don't execute the release, just check script syntax.

**-p** , **--printonly**
: Don't execute the release, just check script syntax and print the YAML to be run to stdout.

**-s** , **--skippreflight**
: Skip preflight sections if they exist.

**-o** , **--onlypreflight**
: Only run preflight sections.

**-L [LOGFILE]** , **--logfile [LOGFILE]**
: Adds a LogOutput type to the **script** (s) being run. If *LOGFILE* is not specified then taboot-YYYY-MM-DD-HHMMSS.log will be used.

**-C CONCURRENCY** , **--concurrency CONCURRENCY**
: Set the concurrency for the input **script** (s). Give as an integer, or *all* for max concurrency.

**-E** , **--edit**
: Edit the input **script** (s) before running them using $EDITOR. This falls back to emacs and then vi. The **tabootv** command will choose vi automatically.

## Author

Taboot was originally written by John Eckersberg. Tim Bielawa is the current maintainer. See the AUTHORS file for a complete list of contributors.

## Copyright

Copyright © 2009-2011, Red Hat, Inc

Taboot is released under the terms of the GPLv3+ license.

## See Also

**[taboot-tasks](https://linux.die.net/man/5/taboot-tasks)** (5), **[func](https://linux.die.net/man/1/func)** (1)

Taboot home page: [https://fedorahosted.org/Taboot/](https://fedorahosted.org/Taboot/)

HTML Docs: [http://people.redhat.com/~tbielawa/taboot/docs/taboot-latest/](http://people.redhat.com/~tbielawa/taboot/docs/taboot-latest/)