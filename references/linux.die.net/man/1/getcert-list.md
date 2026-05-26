---
title: getcert-list(1) - Linux man page
source: "https://linux.die.net/man/1/getcert-list"
---

# getcert-list(1) - Linux man page

## Name

getcert

## Synopsis

getcert list [options]

## Description

Queries *certmonger* for a list of certificates which it is monitoring or attempting to obtain.

## Enrollment Options

**-c** NAME
: List only entries which use the specified CA. The name of the CA should correspond to one listed by *getcert list-cas* .

## Listing Options

**-r**
: List only entries which are either currently being enrolled or refreshed.

**-t**
: List only entries which are not currently being enrolled or refreshed.

**-d** DIR
: List only entries which use an NSS database in the specified directory for storing the certificate.

**-n** NAME
: List only tracking requests which use an NSS database and the specified nickname for storing the certificate.

**-f** FILE
: List only tracking requests which specify that the certificate should be stored in file.

**-i** FILE
: List only tracking requests which use this request nickname.

## Bugs

Please file tickets for any that you find at [https://fedorahosted.org/certmonger/](https://fedorahosted.org/certmonger/)

## See Also

***[certmonger](https://linux.die.net/man/8/certmonger)** (8) **[getcert](https://linux.die.net/man/1/getcert)** (1) **[getcert-list-cas](https://linux.die.net/man/1/getcert-list-cas)** (1) **[getcert-request](https://linux.die.net/man/1/getcert-request)** (1) **[getcert-resubmit](https://linux.die.net/man/1/getcert-resubmit)** (1) **[getcert-start-tracking](https://linux.die.net/man/1/getcert-start-tracking)** (1) **[getcert-stop-tracking](https://linux.die.net/man/1/getcert-stop-tracking)** (1) **[certmonger-certmaster-submit](https://linux.die.net/man/8/certmonger-certmaster-submit)** (8) **[certmonger-ipa-submit](https://linux.die.net/man/8/certmonger-ipa-submit)** (8)*

## Referenced By

**[certmaster-getcert](https://linux.die.net/man/1/certmaster-getcert)** (1), **[certmonger-dogtag-ipa-renew-agent-submit](https://linux.die.net/man/8/certmonger-dogtag-ipa-renew-agent-submit)** (8), **[ipa-getcert](https://linux.die.net/man/1/ipa-getcert)** (1), **[selfsign-getcert](https://linux.die.net/man/1/selfsign-getcert)** (1)