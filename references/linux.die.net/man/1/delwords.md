---
title: delwords(1) - Linux man page
source: "https://linux.die.net/man/1/delwords"
---

# delwords(1) - Linux man page

## Name

delwords - Deleting words from specified dictionary collectively

## Synopsis

**delwords [{-cs|-cannaserver} *cannaserver* ] dicname**

## Description

*delwords* deletes words from specified dictionary according to the word information from the standard input. The standard input must be in a format of ''Text Dictionary format'' of Canna.

*dicname* must be a ''Text Dictionary format'' which can be rewritten.

## Options

-cs *cannaserver* (or -cannaserver *cannaserver* )
: Specifies the hostname on which the specified dictionary is expected to exist.

## Example

```
% delwords mydic < remwords
```

Deletes words defined in *remwords* from *mydic* .

```
% catdic mydic | delwords mydic
```

Clears the contents of *mydic* .