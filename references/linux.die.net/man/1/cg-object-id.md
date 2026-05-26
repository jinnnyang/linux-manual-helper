---
title: cg-object-id(1) - Linux man page
source: "https://linux.die.net/man/1/cg-object-id"
---

# cg-object-id(1) - Linux man page

## Name

cg-object-id - get sha1 id of commit or tree associated with given id or head

## Synopsis

cg-object-id [-c | -d | -n | -p | -t] [OBJECT_ID]

## Description

If the ID is not provided, HEAD is used. The default behavior is to show the commit ID.

## Options

-c

: Get ID of commit matching the object ID (error out if it is not a commit). This is the default if you do not pass any parameter as well, but that is only for the human usage. For clarity, all scripted usage of cg-object-id should use -c explicitly if it wants a commit.

-d
: Get a commit description in form of a short string. It shows the most recent tag in past of the commit and if it is not the commit itself, it appends first few chars of the commit id to id. See **[git-describe](https://linux.die.net/man/1/git-describe)** (1) for details.

-n
: Normalize only - don't check the object type.

-p
: Get ID of the first parent commit of a given revision or HEAD. NOTE: Multiple SHA1s separated by newlines will be returned for commits with multiple parents.

-t
: Get ID of tree associated with given commit or HEAD.

OBJECT_ID
: An ID resolving to a commit.

-h, --help
: Print usage summary.

--long-help
: Print user manual. The same as found in gitlink:cg-object-id[1].

## Copyright

Copyright © Petr Baudis, Pavel Roskin, Philip Pokorny 2005

## See Also

cg-object-id is part of gitlink:cogito[7], a toolkit for managing gitlink:git[7] trees.