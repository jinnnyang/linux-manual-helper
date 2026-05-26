---
title: "cg-rm(1): remove files from git repository - Linux man page"
source: "https://linux.die.net/man/1/cg-rm"
---

# cg-rm(1) - Linux man page

## Name

cg-rm - remove files from a git repository

## Synopsis

cg-rm [-f] [-n] [-r] FILE...

## Description

Takes a list of file names at the command line, and schedules them for removal from the GIT repository at the next commit.

## Options

-f

: Also delete the files from the tree physically.

-n
: Do not delete the files from the tree physically, if they are still there. So it effectively just makes Cogito to stop caring about the file. This is the default.

-r
: If you pass cg-rm this flag and any directory names, it will try to remove files in those directories recursively.

-h, --help
: Print usage summary.

--long-help
: Print user manual. The same as found in gitlink:cg-rm[1].

## Copyright

Copyright © Petr Baudis, 2005

## See Also

cg-rm is part of gitlink:cogito[7], a toolkit for managing gitlink:git[7] trees.