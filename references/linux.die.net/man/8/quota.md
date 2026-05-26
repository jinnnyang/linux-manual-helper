---
title: "quota(8): report/fix quota usage - Linux man page"
source: "https://linux.die.net/man/8/quota"
---

# quota(8) - Linux man page

*

## Name

quota - report and optionally fix quota usage

## Synopsis

**quota** [ **-C** *config-file* ] [ **-d** *domain* ] [ **-f** ] [ *mailbox-prefix* ... ]

## Description

*Quota* generates a report listing quota roots, giving their limits and usage. If the *-f* option is given, *quota* first fixes any inconsistencies in the quota subsystem, such as mailboxes with the wrong quota root or quota roots with the wrong quota usage reported. If an optional *domain* is given, the quota listing (and inconsistency fixing) is performed in that domain rather than the default domain. If any optional *mailbox-prefix* arguments are given, the quota listing (and inconsistency fixing) is limited to quota roots with names that start with one of the given prefixes.

Running *quota* with both the *-f* option and *mailbox-prefix* arguments is not recommended.

*Quota* reads its configuration options out of the ***[imapd.conf](https://linux.die.net/man/5/imapd.conf)** (5)* file unless specified otherwise by **-C** .

## Options

**-C** *config-file*
: Read configuration options from *config-file* .

**-d** *domain*
: List/fix quotas in *domain* .

**-f**
: Fix any inconsistencies in the quota subsystem before generating a report.

## Files

**/etc/imapd.conf**

## Referenced By

**[quota_selinux](https://linux.die.net/man/8/quota_selinux)** (8), **[reconstruct](https://linux.die.net/man/8/reconstruct)** (8)