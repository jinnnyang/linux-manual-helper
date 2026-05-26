---
title: hfs_start_volume(8) - Linux man page
source: "https://linux.die.net/man/8/hfs_start_volume"
---

# hfs_start_volume(8) - Linux man page

## Name

hfs_start_volume - hekafs start volume in cluster

## Synopsis

**hfs_start_volume** *volume*

## Description

Start the daemons on one or more servers which will provide access (for all enabled tenants) to a previously defined volume.

## Examples

To start a volume:

% hfs_start_volume vol_a

## See Also

**[hfs_add_directory](https://linux.die.net/man/8/hfs_add_directory)** (8), **[hfs_add_node](https://linux.die.net/man/8/hfs_add_node)** (8), **[hfs_add_tenant](https://linux.die.net/man/8/hfs_add_tenant)** (8), **[hfs_add_volume](https://linux.die.net/man/8/hfs_add_volume)** (8), **[hfs_delete_tenant](https://linux.die.net/man/8/hfs_delete_tenant)** (8), **[hfs_enable_tenant](https://linux.die.net/man/8/hfs_enable_tenant)** (8), **[hfs_list_tenants](https://linux.die.net/man/8/hfs_list_tenants)** (8), **[hfs_list_volumes](https://linux.die.net/man/8/hfs_list_volumes)** (8), **[hfs_mount](https://linux.die.net/man/8/hfs_mount)** (8), **[hfs_delete_volume](https://linux.die.net/man/8/hfs_delete_volume)** (8), **[hfs_stop_volume](https://linux.die.net/man/8/hfs_stop_volume)** (8), **[hfs_update_cert](https://linux.die.net/man/8/hfs_update_cert)** (8), **[gluster](https://linux.die.net/man/8/gluster)** (8), **[hekafs](https://linux.die.net/man/8/hekafs)** (8)

## Diagnostics

Exit status is normally 0; if an error occurs, exit status is 1.

## Copyright Notice

Copyright © 2011 Red Hat, Inc.