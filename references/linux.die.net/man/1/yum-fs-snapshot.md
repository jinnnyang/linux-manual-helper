---
title: yum-fs-snapshot(1) - Linux man page
source: "https://linux.die.net/man/1/yum-fs-snapshot"
---

# yum-fs-snapshot(1) - Linux man page

## Name

**yum-fs-snapshot**

## Synopsis

The **yum-fs-snapshot** package

## Description

*****yum-fs-snapshot** (1)*** is a Yum plugin for taking snapshots of your filesystems before running a yum transaction. By default it will take a snapshot of any filesystem that can be snapshotted, which currently is limited to BTRFS filesystems. However, all filesystems built on LVM logical volumes may be snapshotted at the block level using LVM snapshots. LVM snapshot support is provided for the purpose of system rollback. As such LVM snapshots will only be created if the kernel supports the "snapshot-merge" DM target.

## Files

**yum-fs-snapshot** uses a configuration file for its specific actions: */etc/yum/pluginconf.d/fs-snapshot.conf*

## See Also

```
yum-fs-snapshot.conf (5)
```

## Authors

```
Josef Bacik <josef@toxicpanda.com>

Mike Snitzer <msnitzer@fedoraproject.org>
```

## See Also

***yum** (1) **[yum-fs-snapshot.conf](https://linux.die.net/man/5/yum-fs-snapshot.conf)** (5)*