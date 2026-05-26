---
title: certmaster-sync(1) - Linux man page
source: "https://linux.die.net/man/1/certmaster-sync"
---

# certmaster-sync(1) - Linux man page

## Name

certmaster-sync -- synchronize client certificates with Func.

## Synopsis

certmaster-sync [-f|--force]

## Description

certmaster-sync synchronizes client certificates amongst certmaster clients via Func. It is assumed that the hosts who have requested certificates are reachable via Func for synchronization operations.

certmaster-sync by default is called as a post-sign and post-clean trigger. In order to enable synchronization you must set **sync_certs** to **True** , see **CONFIGURATION VALUES** below.

The synchronization occurs by querying remote Func methods in **certmastermod** on the minion hosts. This will gather information, copy any new certificates, and remove any certificates that have been cleaned.

## Options

-f, --force

: Override the configuration value for **sync_certs** in */etc/certmaster/certmaster.conf*

## Configuration Values

sync_certs

: **sync_certs** determines whether or not the script will actually synchronize or if it will exit with no operation. You can use -f|--force to override this configuration value. (Default: False)

## Additonal Resources

See [https://fedorahosted.org/certmaster](https://fedorahosted.org/certmaster). It's a Wiki. See also [https://fedorahosted.org/func](https://fedorahosted.org/func)

## Author

John Eckersberg <[jeckersb@redhat.com](mailto:jeckersb@redhat.com)>