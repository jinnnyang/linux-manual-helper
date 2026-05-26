---
title: git-http-fetch(1) - Linux man page
source: "https://linux.die.net/man/1/git-http-fetch"
---

# git-http-fetch(1) - Linux man page

## Name

git-http-fetch - Download from a remote git repository via HTTP

## Synopsis

*git http-fetch* [-c] [-t] [-a] [-d] [-v] [-w filename] [--recover] [--stdin] <commit> <url>

## Description

Downloads a remote git repository via HTTP.

## Options

commit-id

: Either the hash or the filename under [URL]/refs/ to pull.

-c
: Get the commit objects.

-t
: Get trees associated with the commit objects.

-a
: Get all the objects.

-v
: Report what is downloaded.

-w <filename>
: Writes the commit-id into the filename under $GIT_DIR/refs/<filename> on the local end after the transfer is complete.

--stdin
: Instead of a commit id on the command line (which is not expected in this case), *git http-fetch* expects lines on stdin in the format
: 
  ```
  <commit-id>['\t'<filename-as-in--w>]
  ```

--recover
: Verify that everything reachable from target is fetched. Used after an earlier fetch is interrupted.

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