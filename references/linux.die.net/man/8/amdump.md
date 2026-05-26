---
title: "amdump(8): back up all disks in Amanda config - Linux man page"
source: "https://linux.die.net/man/8/amdump"
---

# amdump(8) - Linux man page

## Name

amdump - back up all disks in an *Amanda* configuration

## Synopsis

**amdump** *config* [ *host* [ *disk* ...]...] [-o *configoption* ]...

## Description

**Amdump** switches to the appropriate *Amanda* configuration directory, e.g. /usr/local/etc/amanda/ *config* , then attempts to back up every disk specified by the *amanda.conf* file. **Amdump** is normally run by **cron** .

You can specify many host/disk expressions, only disks that match an expression will be dumped. All disks are dumped if no expressions are given.

If the file /usr/local/etc/amanda/ *config* /hold exists, **amdump** will wait until it is removed before starting the backups. This allows scheduled backups to be delayed when circumstances warrant, for example, if the tape device is being used for some other purpose. While waiting, **amdump** checks for the hold file every minute.

See the **[amanda](https://linux.die.net/man/8/amanda)** (8) man page for more details about *Amanda* .

## Options

*host* [ *disk* ]*

: Specify the host and disk on which the command will work.

**-o** *configoption*
: See the " **CONFIGURATION OVERRIDE** " section in **[amanda](https://linux.die.net/man/8/amanda)** (8).

## Example

Here is a typical crontab entry. It runs **amdump** every weeknight at 1 a.m. as user **bin** :

```
0 1 * * 1-5 bin /usr/local/sbin/amdump daily
```

Please see the **[crontab](https://linux.die.net/man/5/crontab)** (5) or **[crontab](https://linux.die.net/man/1/crontab)** (1) manual page for the correct crontab format for your system.

## Messages

amdump: waiting for hold file to be removed

: The "hold" file exists and **amdump** is waiting for it to be removed before starting backups.

amdump: amdump or amflush is already running, or you must run amcleanup
: Amdump detected another **amdump** or **amflush** running, or the remains of a previous incomplete **amdump** or **amflush** run. This run is terminated. If the problem is caused by the remains of a previous run, you must execute **[amcleanup](https://linux.die.net/man/8/amcleanup)** (8) and then rerun **amdump** .

## Exit Code

The exit code of **amdump** is the ORed value of:

```
0  = success
1  = error
2  = a dle give strange message
4  = a dle failed
8  = Don't know the status of a dle (RESULT_MISSING in the report)
16 = tape error or no more tape
```

## See Also

**[amanda](https://linux.die.net/man/8/amanda)** (8), **[amcheck](https://linux.die.net/man/8/amcheck)** (8), **[amcleanup](https://linux.die.net/man/8/amcleanup)** (8), **[amrestore](https://linux.die.net/man/8/amrestore)** (8), **[amflush](https://linux.die.net/man/8/amflush)** (8), **[cron](https://linux.die.net/man/8/cron)** (8), : [http://wiki.zmanda.com](http://wiki.zmanda.com/)

## Authors

**James da Silva** <[jds@amanda.org](mailto:jds@amanda.org)>

**Stefan G. Weichinger** <[sgw@amanda.org](mailto:sgw@amanda.org)>

## Referenced By

**[amadmin](https://linux.die.net/man/8/amadmin)** (8), **[amanda-auth](https://linux.die.net/man/7/amanda-auth)** (7), **[amfetchdump](https://linux.die.net/man/8/amfetchdump)** (8), **[amlabel](https://linux.die.net/man/8/amlabel)** (8), **[amplot](https://linux.die.net/man/8/amplot)** (8), **[amservice](https://linux.die.net/man/8/amservice)** (8), **[amstatus](https://linux.die.net/man/8/amstatus)** (8), **[amtoc](https://linux.die.net/man/8/amtoc)** (8)