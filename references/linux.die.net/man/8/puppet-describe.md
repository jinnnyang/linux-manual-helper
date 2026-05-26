---
title: "puppet-describe(8): help about resource types - Linux man page"
source: "https://linux.die.net/man/8/puppet-describe"
---

# puppet-describe(8) - Linux man page

## Name

**puppet-describe** - Display help about resource types

## Synopsis

Prints help about Puppet resource types, providers, and metaparameters.

## Usage

puppet describe [-h|--help] [-s|--short] [-p|--providers] [-l|--list] [-m|--meta]

## Options

--help
: Print this help text

--providers
: Describe providers in detail for each type

--list
: List all types

--meta
: List all metaparameters

--short
: List only parameters without detail

## Example

```
$ puppet describe --list
$ puppet describe file --providers
$ puppet describe user -s -m
```

## Author

David Lutterkort

## Copyright

Copyright © 2011 Puppet Labs, LLC Licensed under the Apache 2.0 License