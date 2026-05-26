---
title: swift-account-audit(8) - Linux man page
source: "https://linux.die.net/man/8/swift-account-audit"
---

# swift-account-audit(8) - Linux man page

## Name

swift-account-audit - manually audit swift accounts

## Synopsis

**swift-account-audit** [options] [url 1] [url 2]

## Description

Manually checks the integrity of swift accounts.

## Options

**-c [concurrency]**
: Set the concurrency, default 50.TP **-r [ring dir]** Ring locations, default /etc/swift.TP **-e [filename]** File for writing a list of inconsistent urls.TP **-d** Also download files and verify md5

## Author

This stub was created by Silas Sewell for the Fedora Project.

## See Also

***[swift-account-auditor](https://linux.die.net/man/8/swift-account-auditor)** (8)*