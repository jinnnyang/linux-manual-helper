---
title: spacewalk-pylint(8) - Linux man page
source: "https://linux.die.net/man/8/spacewalk-pylint"
---

# spacewalk-pylint(8) - Linux man page

## Name

spacewalk-pylint - Pylint configured for Spacewalk

## Synopsis

```
spacewalk-pylint directory1 [directory2 ...]
```

## Description

spacewalk-pylint runs pylint for every *.py in directories passed as argument. It runs ordinary pylint with /etc/spacewalk-pylint.rc as configuration file.

You very probably do not want to run it by yourself. It is run automaticaly during build process.

## Files

/etc/spacewalk-pylint.rc