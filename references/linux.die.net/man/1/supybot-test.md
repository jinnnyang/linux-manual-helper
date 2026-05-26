---
title: supybot-test(1) - Linux man page
source: "https://linux.die.net/man/1/supybot-test"
---

# supybot-test(1) - Linux man page

## Name

supybot-test - Runs the test suite for a Supybot plugin

## Synopsis

**supybot-test** [ *options* ] *plugins*

## Description

**supybot-test** Runs the test suite for a Supybot plugin

## Options

**--version**
: Show version of program.

**-h** , **--help**
: Show summary of options.

**-c** , **--clean**
: Cleans the various data/conf/logs directories before running tests.

**-t** TIMEOUT **, --timeout=** TIMEOUT
: Specifies the timeout for tests to return responses.

**-v** , **--verbose**
: Sets the verbose flag, logging extra information about each test that runs.

**--no-network**
: Prevents the network-based tests from being run.

**--trace**
: Traces all calls made. Unless you're really in a pinch, you probably shouldn't do this; it results in copious amounts of output.

**, --plugins-dir=** PLUGINSDIR
: Looks in the given directory for plugins and loads the tests for all of them.

## See Also

***[python](https://linux.die.net/man/1/python)** (1)* , ***[supybot](https://linux.die.net/man/1/supybot)** (1)* , ***[supybot-botchk](https://linux.die.net/man/1/supybot-botchk)** (1)* , ***[supybot-wizard](https://linux.die.net/man/1/supybot-wizard)** (1)* , ***[supybot-adduser](https://linux.die.net/man/1/supybot-adduser)** (1)* , ***[supybot-plugin-doc](https://linux.die.net/man/1/supybot-plugin-doc)** (1)* , ***[supybot-plugin-create](https://linux.die.net/man/1/supybot-plugin-create)** (1)*

## Author

This manual page was originally written by James Vega <jamessan at supybot dot com>. Permission is granted to copy, distribute and/or modify this document under the terms of the Supybot license, a BSD-style license.