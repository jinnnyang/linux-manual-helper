---
title: "cg-switch(1): switch your current local branch - Linux man page"
source: "https://linux.die.net/man/1/cg-switch"
---

# cg-switch(1) - Linux man page

## Name

cg-switch - switch your current local branch

## Synopsis

cg-switch [-f] [-n] [-r COMMIT_ID] BRANCH

## Description

gitlink:cg-switch[1] can switch your current local branch (and working copy) to an existing branch, or create a new branch based on a given commit.

Terminology note: This command concerns local branches (also called "heads"), not remote branches (those managed by gitlink:cg-branch-add[1]).

Note that gitlink:cg-switch[1] is meant for permanent switching of your current local branch (permanent in the sense that you are going to work on it; you can obviously gitlink:cg-switch[1] again later). If you want to just causually explore the current state of a particular branch of commit, use gitlink:cg-seek[1].

## Options

-f

: Force the branch's head pointer to be updated to whatever you passed as the *-r* argument even if the branch already exists. WARNING: The pointer to the original contents of the branch will be lost! The contents itself will not be deleted right away, git-fsck-objects --unreachable might help you to find it. Besides, this can get very troublesome if you are pushing the branch out - please refer to the documentation of a close relative, gitlink:cg-admin-uncommit[1].

-n
: Do not switch your current branch to the given branch. This will make cg-switch to only create or update the branch, but leave your working copy alone.

-r COMMIT_ID
: Point the branch at the given commit. Required when creating a new branch (use "HEAD" if you want to just base the new head on the current commit). When switching to an existing branch, the branch pointer is modified if *-r* is passed and confirmed by *-f* .

-h, --help
: Print usage summary.

--long-help
: Print user manual. The same as found in gitlink:cg-switch[1].

## Example Usage

To create a "v1.x" branch based on the commit "v1.0" and switch the working copy to it, making it your current branch, do:

: 
  ```
  $ cg-switch -r v1.0 v1.x
  ```

If you want to create the branch (let's say based on the current commit) but don't switch your working copy to it (so that your current branch stays the same as before), do:
: 
  ```
  $ cg-switch -n -r HEAD v1.x
  ```

If you want to go back to the *master* branch, just do:
: 
  ```
  $ cg-switch master
  ```

To change the "v1.x" branch to refer to the latest commit on the "testing" branch, do (WARNING: you will lose the pointer to the original contents of the "v1.x" branch, be careful!):
: 
  ```
  $ cg-switch -f -r testing v1.x
  ```

## Copyright

Copyright © Yann Dirson, Petr Baudis 2005

## See Also

cg-switch is part of gitlink:cogito[7], a toolkit for managing gitlink:git[7] trees.