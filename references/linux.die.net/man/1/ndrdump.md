---
title: "ndrdump(1): DCE/RPC Packet Parser/Dumper - Linux man page"
source: "https://linux.die.net/man/1/ndrdump"
---

# ndrdump(1) - Linux man page

## Name

ndrdump - DCE/RPC Packet Parser and Dumper

## Synopsis

**ndrdump** [-c context] {pipe} {function} {in|out} {filename}

**ndrdump** [pipe]
**ndrdump**

## Description

ndrdump tries to parse the specified *filename* using Samba's parser for the specified pipe and function. The third argument should be either *in* or *out* , depending on whether the data should be parsed as a request or a reply.

Running ndrdump without arguments will list the pipes for which parsers are available.

Running ndrdump with one argument will list the functions that Samba can parse for the specified pipe.

The primary function of ndrdump is debugging Samba's internal DCE/RPC parsing functions. The file being parsed is usually one exported by wiresharks "Export selected packet bytes" function.

The context argument can be used to load context data from the request packet when parsing reply packets (such as array lengths).

## Version

This man page is correct for version 4.0 of the Samba suite.

## See Also

wireshark, pidl

## Author

This utility is part of the **Samba** [1] suite, which is developed by the global **Samba Team** [2] .

ndrdump was written by Andrew Tridgell.

This manpage was written by Jelmer Vernooij.

## Notes

1.

Samba
: [http://www.samba.org/](http://www.samba.org/)

2.

Samba Team
: [http://www.samba.org/samba/team/](http://www.samba.org/samba/team/)