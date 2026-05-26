---
title: getcert-stop-tracking(1) - Linux man page
source: "https://linux.die.net/man/1/getcert-stop-tracking"
---

# getcert-stop-tracking(1) - Linux man page

## Name

getcert

## Synopsis

getcert stop-tracking [options]

## Description

Tells *certmonger* to stop monitoring or attempting to obtain or refresh a certificate.

## Tracking Options

**-i** NAME
: The certificate was tracked using the request with the specified nickname. If this option is not specified, some combination of **-d** and **-n** or **-f** can be used to specify which certificate should henceforth be forgotten.

## Key and Certificate Storage Options

**-d** DIR
: The certificate is the one stored in the specified NSS database.

**-n** NAME
: The certificate is the one which has this nickname. Only valid with **-d** .

**-t** TOKEN
: If the NSS database has more than one token available, the certificate is stored in this token. This argument only rarely needs to be specified. Only valid with **-d** .

**-f** FILE
: The certificate is or was to be stored in this file.

**-k** FILE
: The private key is or was to be stored in this file. Only valid with **-f** .

## Other Options

**-v**
: Be verbose about errors. Normally, the details of an error received from the daemon will be suppressed if the client can make a diagnostic suggestion.

## Bugs

Please file tickets for any that you find at [https://fedorahosted.org/certmonger/](https://fedorahosted.org/certmonger/)

## See Also

***[certmonger](https://linux.die.net/man/8/certmonger)** (8) **[getcert](https://linux.die.net/man/1/getcert)** (1) **[getcert-list](https://linux.die.net/man/1/getcert-list)** (1) **[getcert-list-cas](https://linux.die.net/man/1/getcert-list-cas)** (1) **[getcert-request](https://linux.die.net/man/1/getcert-request)** (1) **[getcert-resubmit](https://linux.die.net/man/1/getcert-resubmit)** (1) **[getcert-start-tracking](https://linux.die.net/man/1/getcert-start-tracking)** (1) **[certmonger-certmaster-submit](https://linux.die.net/man/8/certmonger-certmaster-submit)** (8) **[certmonger-ipa-submit](https://linux.die.net/man/8/certmonger-ipa-submit)** (8)*

## Referenced By

**[certmaster-getcert](https://linux.die.net/man/1/certmaster-getcert)** (1), **[certmonger-dogtag-ipa-renew-agent-submit](https://linux.die.net/man/8/certmonger-dogtag-ipa-renew-agent-submit)** (8), **[ipa-getcert](https://linux.die.net/man/1/ipa-getcert)** (1), **[selfsign-getcert](https://linux.die.net/man/1/selfsign-getcert)** (1)