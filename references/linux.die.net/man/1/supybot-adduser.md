---
title: supybot-adduser(1) - Linux man page
source: "https://linux.die.net/man/1/supybot-adduser"
---

# supybot-adduser(1) - Linux man page

## Name

supybot-adduser - Adds a user to a Supybot users.conf file

## Synopsis

**supybot-adduser** [ *options* ] *users.conf*

## Description

**supybot-adduser** adds a user to the specified users.conf file.

## Options

**--version**
: Show version of program.

**-h** , **--help**
: Show summary of options.

**-u** NAME **, --username=** NAME
: Specifies the username to use for the new user.

**-p** PASSWORD **, --password=** PASSWORD
: Specifies the password to use for the new user.

**-c** CAPABILITY **, --capability=** CAPABILITY
: Capability the user should have; this option may be given multiple times.

## See Also

***[python](https://linux.die.net/man/1/python)** (1)* , ***[supybot](https://linux.die.net/man/1/supybot)** (1)* , ***[supybot-test](https://linux.die.net/man/1/supybot-test)** (1)* , ***[supybot-botchk](https://linux.die.net/man/1/supybot-botchk)** (1)* , ***[supybot-wizard](https://linux.die.net/man/1/supybot-wizard)** (1)* , ***[supybot-plugin-doc](https://linux.die.net/man/1/supybot-plugin-doc)** (1)* , ***[supybot-plugin-create](https://linux.die.net/man/1/supybot-plugin-create)** (1)*

## Author

This manual page was originally written by James Vega <jamessan at supybot dot com>. Permission is granted to copy, distribute and/or modify this document under the terms of the Supybot license, a BSD-style license.