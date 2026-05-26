---
title: "warnquota(8): send mail to users over quota - Linux man page"
source: "https://linux.die.net/man/8/warnquota"
---

# warnquota(8) - Linux man page

## Name

warnquota - send mail to users over quota

## Synopsis

**warnquota** [ **-ugsid** ] [ **-F** *quotaformat* ] [ **-q** *quotatab* ] [ **-c** *configfile* ] [ **-a** *adminsfile* ]

## Description

**warnquota** checks the disk quota for each local filesystem and mails a warning message to those users who have reached their softlimit. It is typically run via **[cron](https://linux.die.net/man/8/cron)** (8).

**-F, --format=** *quotaformat*
: Perform setting for specified format (ie. don't perform format autodetection). Possible format names are: **vfsold** Original quota format with 16-bit UIDs / GIDs, **vfsv0** Quota format with 32-bit UIDs / GIDs, 64-bit space usage, 32-bit inode usage and limits, **vfsv1** Quota format with 64-bit quota limits and usage, **rpc** (quota over NFS), **xfs** (quota on XFS filesystem)

**-q, --quota-tab=** *quotatab*
: Use *quotatab* instead of */etc/quotatab* as file with device description strings (see example file for syntax).

**-c, --config=** *configfile*
: Use *configfile* instead of */etc/warnquota.conf* as configuration file (see example file for syntax).

**-a, --admins-file=** *adminsfile*
: Use *adminsfile* instead of */etc/quotagrpadmins* as a file with administrators of the groups.

**-u, --user**
: check whether users are not exceeding quotas (default).

**-g, --group**
: check whether groups are not exceeding quotas. If group is exceeding quota a mail is sent to the user specified in /etc/quotagrpadmins.

**-s, --human-readable**
: Try to report used space, number of used inodes and limits in more appropriate units than the default ones.

**-i, --no-autofs**
: ignore mountpoints mounted by automounter.

**-d, --no-details**
: do not attach quota report in email.

## Files

**aquota.user**

quota file at the filesystem root (version 2 quota, non-XFS filesystems)

**quota.user**

quota file at the filesystem root (version 1 quota, non-XFS filesystems)

**/etc/warnquota.conf**

configuration file

**/etc/quotatab**

device description

**/etc/quotagrpadmins**

administrators of the groups

**/etc/mtab**

default filesystems

**/etc/passwd**

default set of users

## See Also

**[quota](https://linux.die.net/man/1/quota)** (1), **[cron](https://linux.die.net/man/8/cron)** (8), **[edquota](https://linux.die.net/man/8/edquota)** (8).

## Authors

**warnquota** (8) was written by Marco van Wieringen <[mvw@planets.elm.net](mailto:mvw@planets.elm.net)>, modifications by Jan Kara <[jack@suse.cz](mailto:jack@suse.cz)>. This reference page written by Heiko Schlittermann <[heiko@lotte.sax.de](mailto:heiko@lotte.sax.de)>, modifications by Jan Kara

## Referenced By

**[quotaon](https://linux.die.net/man/8/quotaon)** (8), **[repquota](https://linux.die.net/man/8/repquota)** (8), **[xfs_quota](https://linux.die.net/man/8/xfs_quota)** (8)