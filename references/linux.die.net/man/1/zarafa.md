---
title: "zarafa(1): Zarafa server overview - Linux man page"
source: "https://linux.die.net/man/1/zarafa"
---

# zarafa(1) - Linux man page

## Name

zarafa - Zarafa server overview.

## Description

Zarafa is a full-featured e-mail and groupware solution, focused towards clients using the MAPI standard. The Zarafa suite consists of the following parts:

zarafa-server

: The main server process, accepting client connections, and managing storage and retrieval of data from the database.

zarafa-spooler
: The outgoing e-mail spooler. This service makes sure that e-mails sent by clients are converted to internet e-mail and forwarded to an SMTP server.

zarafa-dagent
: The Zarafa delivery agent is called by your MTA to deliver an incoming e-mail message into a user's inbox.

zarafa-admin
: The admin program can be started from the command line to perform various administrational tasks such add creating users, and managing groups.

zarafa-monitor
: The monitor server process monitors user stores for quota limits. When a user goes over the warning quota level, zarafa-monitor will issue a warning e-mail.

zarafa-gateway
: The gateway server process enables POP3 and/or IMAP connectivity to the Zarafa server. Users with other non-Outlook or webaccess clients can still retreive their e-mail from the server.

zarafa-passwd
: The passwd program can be started from the command line to update the user password when the server is running with dbplugin.

zarafa-fsck
: The fsck program can be started from the command line to check and possibly fix broken items in your calendar or tasks folder.

zarafa-backup
: The backup tool creates an incremental dump of a store. The data can be restored by the **zarafa-restore** tool. This tool can be used as a brick-level-backup. It can not be used as a disaster-recovery tool.

zarafa-restore
: The restore tool reads data from a backup create by **zarafa-backup** . You can restore single items or folders. To restore a complete store, you can use the example script found in /usr/share/zarafa/zarafa-backup-helpers.

zarafa-ical
: The iCal/CalDAV gateway enables users to retrieve their own Zarafa calendar using the iCalendar standard.

zarafa-licensed
: The zarafa-licensed daemon is used for licensing query information from non-free parts of the zarafa product. You must run this daemon if you wish to use non-free components of the zarafa product, like access from Windows environments.

zarafa-report
: A reporting program used by zarafa-licensed to send license reports to the zarafa-server using a secured connection.

zarafa-stats
: A simple program that dumps some statistics the zarafa-server program collects.

zarafa-cfgchecker
: This program tests for common configuration errors for a given config file.'

zarafa-indexer
: The zarafa-indexer daemon is used to index all messages for all users in the zarafa-server. Indexing messages greatly enhances the search performance of the zarafa-server.

## Author

Written by Zarafa.

## See Also

**[zarafa-server](https://linux.die.net/man/1/zarafa-server)** (1) **[zarafa-spooler](https://linux.die.net/man/1/zarafa-spooler)** (1) **[zarafa-dagent](https://linux.die.net/man/1/zarafa-dagent)** (1) **[zarafa-admin](https://linux.die.net/man/1/zarafa-admin)** (1) **[zarafa-monitor](https://linux.die.net/man/1/zarafa-monitor)** (1) **[zarafa-gateway](https://linux.die.net/man/1/zarafa-gateway)** (1) **[zarafa-passwd](https://linux.die.net/man/1/zarafa-passwd)** (1) **[zarafa-fsck](https://linux.die.net/man/1/zarafa-fsck)** (1) **zarafa-backup** (1) **zarafa-restore** (1) **[zarafa-ical](https://linux.die.net/man/1/zarafa-ical)** (1) **zarafa-licensed** (1) **zarafa-report** (1) **[zarafa-stats](https://linux.die.net/man/1/zarafa-stats)** (1) **zarafa-cfgchecker** (1) **[zarafa-indexer](https://linux.die.net/man/1/zarafa-indexer)** (1)