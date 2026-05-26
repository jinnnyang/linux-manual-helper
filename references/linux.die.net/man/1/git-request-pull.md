---
title: git-request-pull(1) - Linux man page
source: "https://linux.die.net/man/1/git-request-pull"
---

# git-request-pull(1) - Linux man page

## Name

git-request-pull - Generates a summary of pending changes

## Synopsis

*git request-pull* <start> <url> [<end>]

## Description

Summarizes the changes between two commits to the standard output, and includes the given URL in the generated summary.

## Options

<start>

: Commit to start at.

<url>
: URL to include in the summary.

<end>
: Commit to end at; defaults to HEAD.

## Author

Written by Ryan Anderson < **[ryan@michonline.com](mailto:ryan@michonline.com)** [1] > and Junio C Hamano < **[gitster@pobox.com](mailto:gitster@pobox.com)** [2] >

## Documentation

Documentation by Junio C Hamano and the git-list < **[git@vger.kernel.org](mailto:git@vger.kernel.org)** [3] >.

## Git

Part of the **[git](https://linux.die.net/man/1/git)** (1) suite

## Notes

1.

[ryan@michonline.com](mailto:ryan@michonline.com)
: [mailto:ryan@michonline.com](mailto:ryan@michonline.com)

2.

[gitster@pobox.com](mailto:gitster@pobox.com)
: [mailto:gitster@pobox.com](mailto:gitster@pobox.com)

3.

[git@vger.kernel.org](mailto:git@vger.kernel.org)
: [mailto:git@vger.kernel.org](mailto:git@vger.kernel.org)

## Referenced By

**[gitworkflows](https://linux.die.net/man/7/gitworkflows)** (7)