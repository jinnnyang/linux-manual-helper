---
title: swift-account-reaper(8) - Linux man page
source: "https://linux.die.net/man/8/swift-account-reaper"
---

# swift-account-reaper(8) - Linux man page

## Name

swift-account-reaper - daemon that removes data from deleted swift accounts

## Synopsis

**swift-account-reaper** CONFIG_FILE [once]

## Description

Removes data from status=DELETED accounts. The account is not deleted immediately by the services call, but instead the account is simply marked for deletion by setting the status column in the account_stat table of the account database. This account reaper scans for such accounts and removes the data in the background. The background deletion process will occur on the primary account server for the account.

## Author

This stub was created by Silas Sewell for the Fedora Project.