---
title: at.allow(5) - Linux man page
source: "https://linux.die.net/man/5/at.allow"
---

# at.allow(5) - Linux man page

## Name

at.allow, at.deny - determine who can submit jobs via at or batch

## Description

The */etc/at.allow* and */etc/at.deny* files determine which user can submit commands for later execution via **[at](https://linux.die.net/man/1/at)** (1) or **[batch](https://linux.die.net/man/1/batch)** (1) **.**

The format of the files is a list of usernames, one on each line. Whitespace is not permitted.

The superuser may always use **at** .

If the file */etc/at.allow* exists, only usernames mentioned in it are allowed to use **at** .

If */etc/at.allow* does not exist, */etc/at.deny* is checked.

## See Also

**[at](https://linux.die.net/man/1/at)** (1), **atrun** (1), **[cron](https://linux.die.net/man/8/cron)** (8), **[crontab](https://linux.die.net/man/1/crontab)** (1), **[atd](https://linux.die.net/man/8/atd)** (8).