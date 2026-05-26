---
title: guilt-patchbomb(1) - Linux man page
source: "https://linux.die.net/man/1/guilt-patchbomb"
---

# guilt-patchbomb(1) - Linux man page

## Name

guilt-patchbomb - Email a series of commits interactively

## Synopsis

*guilt-patchbomb* [-n] [--in-reply-to <msgid>] [--git] [<hash> | <since>..[<until>] | ..<until>]

## Description

Send a series of commits via email asking for To, CC and other information interactively.

## Options

-n

: Don't send

--in-reply-to <msgid>
: Set the In-reply-to header to the specified message id. This allows the patches to be sent as replies to an arbitrary message.

--git
: Generate a patch which uses all the features offered by the git diff format (e.g., rename and copy detection).

<hash>
: Only the specified revision.

<since>..[<until>]
: Revisions starting from *<since>* until *<until>* . The *<since>* revision it self is NOT included, while *<until>* is. If *<until>* is not specified, it is assumed to be HEAD.

..<until>
: All revisions until the *<until>* revision (inclusive).

## Author

Written by Josef "Jeff" Sipek < **[jeffpc@josefsipek.net](mailto:jeffpc@josefsipek.net)** [1] >

## Documentation

Documentation by Brandon Philips < **[brandon@ifup.org](mailto:brandon@ifup.org)** [2] >

## Guilt

Part of the linkguilt:guilt[7] suite (Generated for Guilt v0.33)

## Notes

1.

[jeffpc@josefsipek.net](mailto:jeffpc@josefsipek.net)
: [mailto:jeffpc@josefsipek.net](mailto:jeffpc@josefsipek.net)

2.

[brandon@ifup.org](mailto:brandon@ifup.org)
: [mailto:brandon@ifup.org](mailto:brandon@ifup.org)