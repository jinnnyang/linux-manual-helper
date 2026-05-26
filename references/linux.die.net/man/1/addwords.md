---
title: addwords(1) - Linux man page
source: "https://linux.die.net/man/1/addwords"
---

# addwords(1) - Linux man page

## Name

addwords - Adding words to specified dictionary collectively

## Synopsis

**addwords [{-cs|-cannaserver} *cannaserver* ][-l *file* ] dicname**

## Description

*addwords* adds words to specified dictionary according to the word information from the standard input. The standard input must be in a format of ''Text Dictionary format'' of Canna.

*dicname* must be a ''Text Dictionary format'' which can be rewritten.

## Options

-is *cannaserver* (or -cannaserver *cannaserver* )
: Specifies the hostname on which the specified dictionary is expected to exist.

## Example

```
% addwords mydic < newwords
```

Adds words defined in *newwords* to *mydic* .