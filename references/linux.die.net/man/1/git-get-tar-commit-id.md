---
title: git-get-tar-commit-id(1) - Linux man page
source: "https://linux.die.net/man/1/git-get-tar-commit-id"
---

# git-get-tar-commit-id(1) - Linux man page

## Name

git-get-tar-commit-id - Extract commit ID from an archive created using git-archive

## Synopsis

*git get-tar-commit-id* < <tarfile>

## Description

Acts as a filter, extracting the commit ID stored in archives created by *git archive* . It reads only the first 1024 bytes of input, thus its runtime is not influenced by the size of <tarfile> very much.

If no commit ID is found, *git get-tar-commit-id* quietly exists with a return code of 1. This can happen if <tarfile> had not been created using *git archive* or if the first parameter of *git archive* had been a tree ID instead of a commit ID or tag.

## Author

Written by Rene Scharfe < **[rene.scharfe@lsrfire.ath.cx](mailto:rene.scharfe@lsrfire.ath.cx)** [1] >

## Documentation

Documentation by Junio C Hamano and the git-list < **[git@vger.kernel.org](mailto:git@vger.kernel.org)** [2] >.

## Git

Part of the **[git](https://linux.die.net/man/1/git)** (1) suite

## Notes

1.

[rene.scharfe@lsrfire.ath.cx](mailto:rene.scharfe@lsrfire.ath.cx)
: [mailto:rene.scharfe@lsrfire.ath.cx](mailto:rene.scharfe@lsrfire.ath.cx)

2.

[git@vger.kernel.org](mailto:git@vger.kernel.org)
: [mailto:git@vger.kernel.org](mailto:git@vger.kernel.org)