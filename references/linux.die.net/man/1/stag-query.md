---
title: "stag-query.pl(1): aggregare queries - Linux man page"
source: "https://linux.die.net/man/1/stag-query.pl"
---

# stag-query.pl(1) - Linux man page

## Name

stag-query.pl - aggregare queries

## Synopsis

```
stag-query.pl avg person/age file.xml

stag-query.pl sum person/salary file.xml

stag-query.pl 'sub { $agg .= ", ".shift }' person/name file.xml
```

## Description

Performs aggregate queries

## Arguments