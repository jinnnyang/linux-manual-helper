---
title: "nsec3hash(8): make NSEC3 hash - Linux man page"
source: "https://linux.die.net/man/8/nsec3hash"
---

# nsec3hash(8) - Linux man page

## Name

nsec3hash - generate NSEC3 hash

## Synopsis

**nsec3hash** { *salt* } { *algorithm* } { *iterations* } { *domain* }

## Description

**nsec3hash** generates an NSEC3 hash based on a set of NSEC3 parameters. This can be used to check the validity of NSEC3 records in a signed zone.

## Arguments

salt

: The salt provided to the hash algorithm.

algorithm
: A number indicating the hash algorithm. Currently the only supported hash algorithm for NSEC3 is SHA-1, which is indicated by the number 1; consequently "1" is the only useful value for this argument.

iterations
: The number of additional times the hash should be performed.

domain
: The domain name to be hashed.

## See Also

BIND 9 Administrator Reference Manual, RFC 5155.

## Author

Internet Systems Consortium

## Copyright

Copyright © 2009 Internet Systems Consortium, Inc. ("ISC")