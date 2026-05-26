---
title: mydnscheck(8) - Linux man page
source: "https://linux.die.net/man/8/mydnscheck"
---

# mydnscheck(8) - Linux man page

## Name

mydnscheck - Check zone data for consistency and syntax.

## Synopsis

**mydnscheck** [ **-c** , **--consistency** ] [ **-C** , **--consistency-only** ] [ **-D** , **--database=** *dbname* ] [ **-h** , **--host=** *hostname* ] [ **-p** , **--password[=** *password* ]] [ **-u** , **--user=** *username* ] [ **-v** , **--verbose** ] [ **--help** ] [ **--version** ] [ **ZONE** ...]

## Description

**mydnscheck** scans the zones named on the command line for syntax. If no zones are specified, all zones are scanned. If the -c (or -C) option is specified, additional database consistency checks are performed.

The program writes all results to stdout in a format that both humans and computers should be able to read. Each problem found is listed on a separate line, with a TAB character in between each field.

The fields listed are:

**MESSAGE** .. **SOA ID** .. **RR ID** .. **NAME** .. **TTL** .. **TYPE** .. **DATA**

If stderr is a terminal, a progress meter is displayed if scanning all zones.

## Program Options

**-c** , **--consistency**

: Perform database consistency checks in addition to the usual syntax checks

**-C** , **--consistency-only**
: Skip the syntax checks and only perform the database consistency checks.

**-D** , **--database** = *dbname*
: Use the database called *dbname* .

**-h** , **--host** = *hostname*
: Connect to database server at *hostname* .

**-p** , **--pass** = *password*
: Supply *password* when connecting to the database server. If the *password* argument is omitted, it will be prompted on the tty.

**-u** , **--user** = *username*
: Use *username* when connecting to the database server.

**-v** , **--verbose**
: Enable verbose output while running.

**--help**

Display program help and exit.
**--version**
: Output version number and exit.

## Author

Don Moore <[bboy@bboy.net](mailto:bboy@bboy.net)> Howard Wilkinson <[howard@cohtech.com](mailto:howard@cohtech.com)>

## Homepage

[http://mydns.bboy.net](http://mydns.bboy.net/)

## See Also

**[mydns](https://linux.die.net/man/8/mydns)** (8), **[mydns.conf](https://linux.die.net/man/5/mydns.conf)** (5), **[mydnsexport](https://linux.die.net/man/8/mydnsexport)** (8), **[mydnsimport](https://linux.die.net/man/8/mydnsimport)** (8)