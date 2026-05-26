---
title: git-mailsplit(1) - Linux man page
source: "https://linux.die.net/man/1/git-mailsplit"
---

# git-mailsplit(1) - Linux man page

## Name

git-mailsplit - Simple UNIX mbox splitter program

## Synopsis

*git mailsplit* [-b] [-f<nn>] [-d<prec>] [--keep-cr] -o<directory> [--] [<mbox>|<Maildir>...]

## Description

Splits a mbox file or a Maildir into a list of files: "0001" "0002" .. in the specified directory so you can process them further from there.

: 
  **Important**
  
  Maildir splitting relies upon filenames being sorted to output patches in the correct order.

## Options

<mbox>

: Mbox file to split. If not given, the mbox is read from the standard input.

<Maildir>
: Root of the Maildir to split. This directory should contain the cur, tmp and new subdirectories.

-o<directory>
: Directory in which to place the individual messages.

-b
: If any file doesn't begin with a From line, assume it is a single mail message instead of signaling error.

-d<prec>
: Instead of the default 4 digits with leading zeros, different precision can be specified for the generated filenames.

-f<nn>
: Skip the first <nn> numbers, for example if -f3 is specified, start the numbering with 0004.

--keep-cr
: Do not remove \r from lines ending with \r\n.

## Author

Written by Linus Torvalds < **[torvalds@osdl.org](mailto:torvalds@osdl.org)** [1] > and Junio C Hamano < **[gitster@pobox.com](mailto:gitster@pobox.com)** [2] >

## Documentation

Documentation by Junio C Hamano and the git-list < **[git@vger.kernel.org](mailto:git@vger.kernel.org)** [3] >.

## Git

Part of the **[git](https://linux.die.net/man/1/git)** (1) suite

## Notes

1.

[torvalds@osdl.org](mailto:torvalds@osdl.org)
: [mailto:torvalds@osdl.org](mailto:torvalds@osdl.org)

2.

[gitster@pobox.com](mailto:gitster@pobox.com)
: [mailto:gitster@pobox.com](mailto:gitster@pobox.com)

3.

[git@vger.kernel.org](mailto:git@vger.kernel.org)
: [mailto:git@vger.kernel.org](mailto:git@vger.kernel.org)

## Referenced By

**[git-am](https://linux.die.net/man/1/git-am)** (1), **[git-config](https://linux.die.net/man/1/git-config)** (1)