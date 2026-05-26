---
title: miredo-checkconf(8) - Linux man page
source: "https://linux.die.net/man/8/miredo-checkconf"
---

# miredo-checkconf(8) - Linux man page

## Name

miredo-checkconf - Miredo configuration file syntax checking tool

## Synopsis

**miredo-checkconf** [ **config_file** ]

## Descripton

**miredo-checkconf** checks the syntax of a configuration file for Miredo. miredo-checkconf exits with an error code if the syntax was found to be incorrect, contained unused directives or if the file could not be opened.

## Options

**-h** or **--help**

: Display some help and exit.

**-V** or **--version**
: Display program version and exit.

**config_file**
: This optional argument specifies the path to the configuration file to be checked. If not given, the default /etc/miredo/miredo.conf will be assumed.

## Bugs

miredo-checkconf cannot check the syntax of a configuration file for miredo-server.

## Files

*/etc/miredo/miredo.conf*

: The default configuration file.

## See Also

**[miredo.conf](https://linux.die.net/man/5/miredo.conf)** (5), **[miredo](https://linux.die.net/man/8/miredo)** (8)

## Author

Rémi Denis-Courmont <remi at remlab dot net>

[http://www.remlab.net/miredo/](http://www.remlab.net/miredo/)