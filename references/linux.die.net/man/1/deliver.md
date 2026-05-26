---
title: "deliver(1): Dovecot's local mail delivery agent - Linux man page"
source: "https://linux.die.net/man/1/deliver"
---

# deliver(1) - Linux man page

## Name

dovecot-lda - Dovecot's local mail delivery agent

## Synopsis

**dovecot-lda** [ **-ek** ] [ **-a** *address* ] [ **-c** *config_file* ] [ **-d** *username* ] [ **-f** *envelope_sender* ] [ **-m** *mailbox* ] [ **-p** *path* ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&

The **dovecot-lda** is a local mail delivery agent which takes mail from an MTA and delivers it to a user's mailbox, while keeping Dovecot index files up to date.

Main features of the **dovecot-lda** are:

*

Mailbox indexing during mail delivery, providing faster mailbox access later

*

Quota enforcing by the quota plugin

*

Sieve language support by the Pigeonhole sieve plugin

## Options

Options accepted by **dovecot-lda** :

**-a** *address*
: Destination address (e.g. user+ext@domain). Default is the same as *username* .

**-c** *config_file*
: Alternative configuration file path.

**-d** *username*
: Destination *username* . If given, the user information is looked up from userdb. Typically used with virtual users, but not necessarily with system users.

**-e**

If mail gets rejected, write the rejection reason to stderr and exit with status 77 (EX_NOPERM). The default is to send a rejection mail ourself.
**-f** *envelope_sender*
: Envelope sender address.

**-k**

Don't clear all environment at startup.
**-m** *mailbox*
: Destination mailbox (default is **INBOX** ). If the mailbox doesn't exist, it will not be created (unless the *lda_mailbox_autocreate* setting is set to **yes** ). If a message couldn't be saved to the *mailbox* for any reason, it's delivered to **INBOX** instead.

**-p** *path*
: Path to the mail to be delivered instead of reading from stdin. If using maildir the file is hard linked to the destination if possible. This allows a single mail to be delivered to multiple users using hard links, but currently it also prevents deliver from updating cache file so it shouldn't be used unless really necessary.

## Exit Status

**dovecot-lda** will exit with one of the following values:

**0**

Delivery was successful. (EX_OK)

**64**

Invalid parameter given. (EX_USAGE)

**77**

**-e** option was used and mail was rejected. Typically this happens when user is over quota and **quota_full_tempfail = no** is configured. (EX_NOPERM)

**75**

A temporary failure. This is returned for almost all failures. See the log file for details. (EX_TEMPFAIL)

## Files

*/etc/dovecot/dovecot.conf*

: Dovecot's main configuration file.

*/etc/dovecot/conf.d/10-mail.conf*
: Mailbox locations and namespaces.

*/etc/dovecot/conf.d/15-lda.conf*
: LDA specific settings.

*/etc/dovecot/conf.d/90-plugin.conf*
: Plugin specific settings.

*/etc/dovecot/conf.d/90-quota.conf*
: Quota configuration.

## Reporting Bugs

Report bugs, including *doveconf -n* output, to the Dovecot Mailing List <[dovecot@dovecot.org](mailto:dovecot@dovecot.org)>. Information about reporting bugs is available at: [http://dovecot.org/bugreport.html](http://dovecot.org/bugreport.html)

## See Also

**[doveadm](https://linux.die.net/man/1/doveadm)** (1), **[dovecot](https://linux.die.net/man/1/dovecot)** (1), **[doveconf](https://linux.die.net/man/1/doveconf)** (1), **[dsync](https://linux.die.net/man/1/dsync)** (1)

Related MTA specific documentation:

Postfix:
: **[postconf](https://linux.die.net/man/5/postconf)** (5), **[transport](https://linux.die.net/man/5/transport)** (5), **[pipe](https://linux.die.net/man/8/pipe)** (8)

Exim:
The accept router
: [http://exim.org/exim-html-current/doc/html/spec_html/ch16.html](http://exim.org/exim-html-current/doc/html/spec_html/ch16.html)

Generic options for transports
: [http://exim.org/exim-html-current/doc/html/spec_html/ch24.html](http://exim.org/exim-html-current/doc/html/spec_html/ch24.html)

The pipe transport
: [http://exim.org/exim-html-current/doc/html/spec_html/ch29.html](http://exim.org/exim-html-current/doc/html/spec_html/ch29.html)