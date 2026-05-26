---
title: git-prune(1) - Linux man page
source: "https://linux.die.net/man/1/git-prune"
---

# git-prune(1) - Linux man page

## Name

git-prune - Prune all unreachable objects from the object database

## Synopsis

*git prune* [-n] [-v] [--expire <expire>] [--] [<head>...]

## Description

**Note**

In most cases, users should run *git gc* , which calls *git prune* . See the section "NOTES", below.

This runs *git fsck --unreachable* using all the refs available in refs/, optionally with additional set of objects specified on the command line, and prunes all unpacked objects unreachable from any of these head objects from the object database. In addition, it prunes the unpacked objects that are also found in packs by running *git prune-packed* .

Note that unreachable, packed objects will remain. If this is not desired, see **[git-repack](https://linux.die.net/man/1/git-repack)** (1).

## Options

-n

: Do not remove anything; just report what it would remove.

-v
: Report all removed objects.

--
: Do not interpret any more arguments as options.

--expire <time>
: Only expire loose objects older than <time>.

<head>...
: In addition to objects reachable from any of our references, keep objects reachable from listed <head>s.

## Example

To prune objects not used by your repository nor another that borrows from your repository via its .git/objects/info/alternates:

: 
  ```
  $ git prune $(cd ../another && $(git rev-parse --all))
  ```

## Notes

In most cases, users will not need to call *git prune* directly, but should instead call *git gc* , which handles pruning along with many other housekeeping tasks.

For a description of which objects are considered for pruning, see *git fsck* 's --unreachable option.

## See Also

**[git-fsck](https://linux.die.net/man/1/git-fsck)** (1), **[git-gc](https://linux.die.net/man/1/git-gc)** (1), **[git-reflog](https://linux.die.net/man/1/git-reflog)** (1)

## Author

Written by Linus Torvalds < **[torvalds@osdl.org](mailto:torvalds@osdl.org)** [1] >

## Documentation

Documentation by David Greaves, Junio C Hamano and the git-list < **[git@vger.kernel.org](mailto:git@vger.kernel.org)** [2] >.

## Git

Part of the **[git](https://linux.die.net/man/1/git)** (1) suite

## Notes

1.

[torvalds@osdl.org](mailto:torvalds@osdl.org)
: [mailto:torvalds@osdl.org](mailto:torvalds@osdl.org)

2.

[git@vger.kernel.org](mailto:git@vger.kernel.org)
: [mailto:git@vger.kernel.org](mailto:git@vger.kernel.org)