---
title: "bsondump(1): print BSON documents as JSON - Linux man page"
source: "https://linux.die.net/man/1/bsondump"
---

# bsondump(1) - Linux man page

## Name

bsondump - print BSON documents as JSON

## Description

usage: bsondump [options] <bson filename> options:

**--help**
: produce help message

**--version**
: show version information

**-v** [ **--verbose** ]
: be more verbose (include multiple times for more verbosity e.g. **-vvvvv** )

**--objcheck**
: validate object before inserting

**--filter** arg
: filter to apply before inserting

**--type** arg (=json)
: type of output: json,debug

## Copyright

Copyright 2011 10gen

## See Also

For more information, please refer to the MongoDB wiki, available at [http://www.mongodb.org](http://www.mongodb.org/).