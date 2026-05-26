---
title: supybot-botchk(1) - Linux man page
source: "https://linux.die.net/man/1/supybot-botchk"
---

# supybot-botchk(1) - Linux man page

## Name

supybot-botchk - A script to start Supybot if it's not already running.

## Synopsis

**supybot-botchk** [ *options* ]

## Description

**supybot-botchk** is a script that will start Supybot if it detects that one is not currently running. This can be useful for scheduling ***[supybot](https://linux.die.net/man/1/supybot)** (1)* to run via ***[cron](https://linux.die.net/man/8/cron)** (8)* .

## Options

**-h** , **--help**
: Show summary of options.

**-v** , **--verbose**
: Use verbose output when running the script.

**--botdir=** *BOTDIR*
: Determines which directory the bot be started in.

**--pidfile=** *PIDFILE*
: Specifies the name of the pidfile to look for. This should be relative to the given botdir.

**--supybot=** *SUPYBOT*
: Specifies the location of ***[supybot](https://linux.die.net/man/1/supybot)** (1)* . If this is not given, it is assumed that ***[supybot](https://linux.die.net/man/1/supybot)** (1)* is in the user's $PATH.

**--conffile=** *CONFFILE*
: Specifies the path to the bot's configuration file. This will be used when (re)starting the bot.

## See Also

***[python](https://linux.die.net/man/1/python)** (1)* , ***[supybot](https://linux.die.net/man/1/supybot)** (1)* , ***[supybot-test](https://linux.die.net/man/1/supybot-test)** (1)* , ***[supybot-wizard](https://linux.die.net/man/1/supybot-wizard)** (1)* , ***[supybot-adduser](https://linux.die.net/man/1/supybot-adduser)** (1)* , ***[supybot-plugin-doc](https://linux.die.net/man/1/supybot-plugin-doc)** (1)* , ***[supybot-plugin-create](https://linux.die.net/man/1/supybot-plugin-create)** (1)*

## Author

This manual page was originally written by James Vega <jamessan at supybot dot com>. Permission is granted to copy, distribute and/or modify this document under the terms of the Supybot license, a BSD-style license.