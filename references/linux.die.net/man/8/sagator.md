---
title: sagator(8) - Linux man page
source: "https://linux.die.net/man/8/sagator"
---

# sagator(8) - Linux man page

## Name

sagator - an email/web antivirus/antispam gateway

## Synopsis

**sagator** [--help] [--config filename] [--nodaemon] [--logfile logfilename] [--debug level]

## Description

This program is an email/web antivirus/antispam gateway. It is an interface to the postfix, sendmail (or any other smtpd), which runs antivirus and/or spamchecker. It also can be used as *http* proxy with filtering abilities. Its modular architecture can use any combination of antivirus/spamchecker according to configuration.

## Options

-h, --help
: Display a short help text.

-c, --config=filename
: Load "filename" as alternate config. This filename must be without ".py" extension.

-n, --nodaemon
: Don't fork into background after startup. It also implicitly set logfile to stdout. You can change this as next parameter after --nodaemon.

-l, --logfile=logfilename
: Filename to store logs. If it is set to "-", standard output will be used.

--debug=level
: Set debug level to "level". You can specifi level from 0 to 9. Levels over 9 are dangerous. Please do not use them, if you do not know what are you doing.

--test
: Test configuration and exit.

--kill
: Kill all processes and wait for pid file removation.

--wait
: Wait for pid file removation.

## Author

Jan ONDREJ (SAL) <ondrejj (at) salstar.sk>

## See Also

***[sgscan](https://linux.die.net/man/1/sgscan)** (1)* , ***[sgfilter](https://linux.die.net/man/1/sgfilter)** (1)* , ***[sqback](https://linux.die.net/man/8/sqback)** (8)*