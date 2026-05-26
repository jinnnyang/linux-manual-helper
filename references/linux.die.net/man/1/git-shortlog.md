---
title: "git-shortlog(1): Summarize 'git log' output - Linux man page"
source: "https://linux.die.net/man/1/git-shortlog"
---

# git-shortlog(1) - Linux man page

## Name

git-shortlog - Summarize 'git log' output

## Synopsis

```
git log --pretty=short |  git shortlog  [-h] [-n] [-s] [-e] [-w]
 git shortlog  [-n|--numbered] [-s|--summary] [-e|--email] [-w[<width>[,<indent1>[,<indent2>]]]] [<committish>...]
```

## Description

Summarizes *git log* output in a format suitable for inclusion in release announcements. Each commit will be grouped by author and the first line of the commit message will be shown.

Additionally, "[PATCH]" will be stripped from the commit description.

## Options

-h, --help

: Print a short usage message and exit.

-n, --numbered
: Sort output according to the number of commits per author instead of author alphabetic order.

-s, --summary
: Suppress commit description and provide a commit count summary only.

-e, --email
: Show the email address of each author.

-w[<width>[,<indent1>[,<indent2>]]]
: Linewrap the output by wrapping each line at width. The first line of each entry is indented by indent1 spaces, and the second and subsequent lines are indented by indent2 spaces. width, indent1, and indent2 default to 76, 6 and 9 respectively.

## Mapping Authors

The .mailmap feature is used to coalesce together commits by the same person in the shortlog, where their name and/or email address was spelled differently.

If the file .mailmap exists at the toplevel of the repository, or at the location pointed to by the mailmap.file configuration option, it is used to map author and committer names and email addresses to canonical real names and email addresses.

In the simple form, each line in the file consists of the canonical real name of an author, whitespace, and an email address used in the commit (enclosed by *<* and *>* ) to map to the name. For example:

: 
  ```
  Proper Name <commit@email.xx>
  ```

The more complex forms are:
: 
  ```
  <proper@email.xx> <commit@email.xx>
  ```

which allows mailmap to replace only the email part of a commit, and:
: 
  ```
  Proper Name <proper@email.xx> <commit@email.xx>
  ```

which allows mailmap to replace both the name and the email of a commit matching the specified commit email address, and:
: 
  ```
  Proper Name <proper@email.xx> Commit Name <commit@email.xx>
  ```

which allows mailmap to replace both the name and the email of a commit matching both the specified commit name and email address.

Example 1: Your history contains commits by two authors, Jane and Joe, whose names appear in the repository under several forms:
: 
  ```
  Joe Developer <joe@example.com>
  Joe R. Developer <joe@example.com>
  Jane Doe <jane@example.com>
  Jane Doe <jane@laptop.(none)>
  Jane D. <jane@desktop.(none)>
  ```

Now suppose that Joe wants his middle name initial used, and Jane prefers her family name fully spelled out. A proper .mailmap file would look like:
: 
  ```
  Jane Doe         <jane@desktop.(none)>
  Joe R. Developer <joe@example.com>
  ```

Note how there is no need for an entry for < **jane@laptop** [1] .(none)>, because the real name of that author is already correct.

Example 2: Your repository contains commits from the following authors:
: 
  ```
  nick1 <bugs@company.xx>
  nick2 <bugs@company.xx>
  nick2 <nick2@company.xx>
  santa <me@company.xx>
  claus <me@company.xx>
  CTO <cto@coompany.xx>
  ```

Then you might want a .mailmap file that looks like:
: 
  ```
  <cto@company.xx>                       <cto@coompany.xx>
  Some Dude <some@dude.xx>         nick1 <bugs@company.xx>
  Other Author <other@author.xx>   nick2 <bugs@company.xx>
  Other Author <other@author.xx>         <nick2@company.xx>
  Santa Claus <santa.claus@northpole.xx> <me@company.xx>
  ```

Use hash *#* for comments that are either on their own line, or after the email address.

## Author

Written by Jeff Garzik < **[jgarzik@pobox.com](mailto:jgarzik@pobox.com)** [2] >

## Documentation

Documentation by Junio C Hamano.

## Git

Part of the **[git](https://linux.die.net/man/1/git)** (1) suite

## Notes

1.

jane@laptop
: mailto:jane@laptop

2.

[jgarzik@pobox.com](mailto:jgarzik@pobox.com)
: [mailto:jgarzik@pobox.com](mailto:jgarzik@pobox.com)

## Referenced By

**[git-config](https://linux.die.net/man/1/git-config)** (1), **[git-diff-tree](https://linux.die.net/man/1/git-diff-tree)** (1), **[git-log](https://linux.die.net/man/1/git-log)** (1), **[git-rev-list](https://linux.die.net/man/1/git-rev-list)** (1), **[git-show](https://linux.die.net/man/1/git-show)** (1), **[git-whatchanged](https://linux.die.net/man/1/git-whatchanged)** (1)