---
title: "hfs_add_directory(8): hekafs add directory - Linux man page"
source: "https://linux.die.net/man/8/hfs_add_directory"
---

# hfs_add_directory(8) - Linux man page

## Name

hfs_add_directory - hekafs add directory

## Synopsis

**hfs_add_directory** *node:path*

## Description

Add a server directory to the list of those usable as bricks. Directories which represent local-filesystem mount points on servers are automatically in this list.

## Examples

hfs_add_directory addr:path

## See Also

**[hfs_add_node](https://linux.die.net/man/8/hfs_add_node)** (8), **[hfs_add_tenant](https://linux.die.net/man/8/hfs_add_tenant)** (8), **[hfs_add_volume](https://linux.die.net/man/8/hfs_add_volume)** (8), **[hfs_delete_tenant](https://linux.die.net/man/8/hfs_delete_tenant)** (8), **[hfs_enable_tenant](https://linux.die.net/man/8/hfs_enable_tenant)** (8), **[hfs_list_tenants](https://linux.die.net/man/8/hfs_list_tenants)** (8), **[hfs_list_volumes](https://linux.die.net/man/8/hfs_list_volumes)** (8), **[hfs_mount](https://linux.die.net/man/8/hfs_mount)** (8), **[hfs_delete_volume](https://linux.die.net/man/8/hfs_delete_volume)** (8), **[hfs_start_volume](https://linux.die.net/man/8/hfs_start_volume)** (8), **[hfs_stop_volume](https://linux.die.net/man/8/hfs_stop_volume)** (8), **[hfs_update_cert](https://linux.die.net/man/8/hfs_update_cert)** (8), **[gluster](https://linux.die.net/man/8/gluster)** (8), **[hekafs](https://linux.die.net/man/8/hekafs)** (8)

## Diagnostics

Exit status is normally 0; if an error occurs, exit status is 1.

## Copyright Notice

Copyright © 2011 Red Hat, Inc.