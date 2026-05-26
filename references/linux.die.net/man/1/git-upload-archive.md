---
title: git-upload-archive(1) - Linux man page
source: "https://linux.die.net/man/1/git-upload-archive"
---

# git-upload-archive(1) - Linux man page

## Name

git-upload-archive - Send archive back to git-archive

## Synopsis

*git upload-archive* <directory>

## Description

Invoked by *git archive --remote* and sends a generated archive to the other end over the git protocol.

This command is usually not invoked directly by the end user. The UI for the protocol is on the *git archive* side, and the program pair is meant to be used to get an archive from a remote repository.

## Options

<directory>

: The repository to get a tar archive from.

## Author

Written by Franck Bui-Huu.

## Documentation

Documentation by Junio C Hamano and the git-list < **[git@vger.kernel.org](mailto:git@vger.kernel.org)** [1] >.

## Git

Part of the **[git](https://linux.die.net/man/1/git)** (1) suite

## Notes

1.

[git@vger.kernel.org](mailto:git@vger.kernel.org)
: [mailto:git@vger.kernel.org](mailto:git@vger.kernel.org)