---
title: "cg-status(1): status of your working tree - Linux man page"
source: "https://linux.die.net/man/1/cg-status"
---

# cg-status(1) - Linux man page

## Name

cg-status - show status of your working tree

## Synopsis

cg-status [-g] [[-n] -s STATUS] [-w] [-x] [DIRPATH]

## Description

The output includes the list of branches and merge status. Current branch is marked by ">", remote branches are marked by "R".

Then, the files in the working tree are printed out. The output has the following format:

: 
  ```
  <status flag> <file>
  ```

where *<status flag>* can be one of the following:

?
: *<file>* is unknown.

A
: *<file>* has been added.

D
: *<file>* has been deleted.

!
: *<file>* is gone from your working copy but not deleted by gitlink:cg-rm[1].

M
: *<file>* has been touched or modified.

m
: *<file>* has been touched or modified, but will not be automatically committed the next time you call gitlink:cg-commit[1]. This is used during a merge to mark files which contained local changes before the merge.

## Options

If neither -g or -w is passed, both is shown; otherwise, only the corresponding parts are shown.

-g

: Show the GIT repository information.

-n
: Do not show status flags. This is probably useful only when you filter the flags for a single specific flag using the *-s* option.

-s STATUS
: Show only files with the given status flag, e.g. *-s D* . You can list multiple flags ( *-s MmA* ) to filter for all of them.

-w
: Show the working tree file list.

-x
: Don't exclude any files from listing.

DIRPATH
: Path to the directory to use as the base for the working tree file list (instead of the current directory).

-h, --help
: Print usage summary.

--long-help
: Print user manual. The same as found in gitlink:cg-status[1].

## Notes

If a file has been removed with gitlink:cg-rm[1] without using the -f option to remove it physically from the tree it will be reported as both being deleted and unknown. The reason for this is that the file is internally marked as deleted and thus also untracked. After next commit it will only be reported as being untracked.

## Files

$GIT_DIR/info/exclude

: If the file exists it will be used to prune which files to show status for. The format is similar to the dontdiff file; each line contains a pattern for a file or group of files to exclude.

$TREE_DIR/.gitignore
: .gitignore in the working tree will be used as an exclude file. The excludes are applied from the project root approaching the current subdirectory.

## Bugs

One known bug is that when you gitlink:cg-add[1] a new file and then delete it but do not call gitlink:cg-rm[1], it will not be listed in gitlink:cg-status[1] output, but from the merging point of view there will still be "local changes" and gitlink:cg-diff[1] will show a diff.

## Copyright

Copyright © Petr Baudis, 2005 Copyright © Pavel Roskin 2005

## See Also

cg-status is part of gitlink:cogito[7], a toolkit for managing gitlink:git[7] trees.