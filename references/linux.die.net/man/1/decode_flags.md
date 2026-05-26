---
title: decode_flags.pl(1) - Linux man page
source: "https://linux.die.net/man/1/decode_flags.pl"
---

# decode_flags.pl(1) - Linux man page

## Name

decode_flags.pl - decode the flags in Nagios/Object.pm

## Description

The flags in Nagios/Object.pm are currently encoded into a single integer by setting its individual bits. Usually, I'd just use individual flags for each of them, but it was getting to be too many to manage. This is actually pretty easy to handle once you get used to it and very common in C programming.

## Synopsis

```
decode_flags.pl 42
decode_flags.pl NAGIOS_V2 NO_INHERIT
```