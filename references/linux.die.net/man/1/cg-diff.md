---
title: "cg-diff(1): make diff between two git trees - Linux man page"
source: "https://linux.die.net/man/1/cg-diff"
---

# cg-diff(1) - Linux man page

## Name

cg-diff - make a diff between two git trees

## Synopsis

cg-diff [-c] [-m] [-s] [-p] [-r FROM_ID[..TO_ID]] [FILE]...

## Description

Outputs a diff for converting the first tree to the second one. By default compares the current working tree to the state at the last commit. The output will automatically be displayed in a pager unless it is piped to a program.

## Options

-c

: Colorize the diff output

-p
: Show diff to the parent of the current commit (or the commit specified by the -r parameter).

-s
: Summarize the diff by showing a histogram for removed and added lines (similar to the output of **[diffstat](https://linux.die.net/man/1/diffstat)** (1)) and information about added and renamed files and mode changes.

-r FROM_ID[..TO_ID]
: Specify the revisions to diff using either *-r rev1..rev2* or *-r rev1 -r rev2* . If no revision is specified, the current working tree is implied. Note that no revision is different from empty revision which means *-r rev..* compares between *rev* and *HEAD* , while *-r rev* compares between *rev* and working tree.

-m
: Base the diff at the merge base of the -r arguments (defaulting to HEAD and origin).

-h, --help
: Print usage summary.

--long-help
: Print user manual. The same as found in gitlink:cg-diff[1].

## Environment Variables

PAGER

: The pager to display log information in, defaults to less.

PAGER_FLAGS
: Flags to pass to the pager.

CG_LESS
: This is what the $LESS environment variable value will be set to before invoking $PAGER. It defaults to $LESS concatenated with the R flag to allow displaying of colorized output.

## Notes

The *:* is equivalent to *..* in revisions range specification (to make things more comfortable to SVN users). See **[cogito](https://linux.die.net/man/7/cogito)** (7) for more details about revision specification.

## Copyright

Copyright © Petr Baudis, 2005

## See Also

cg-diff is part of gitlink:cogito[7], a toolkit for managing gitlink:git[7] trees.