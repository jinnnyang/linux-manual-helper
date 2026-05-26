---
title: getcert(1) - Linux man page
source: "https://linux.die.net/man/1/getcert"
---

# getcert(1) - Linux man page

## Name

getcert

## Synopsis

getcert request [options]  
getcert resubmit [options]  
getcert start-tracking [options]  
getcert stop-tracking [options]  
getcert list [options]  
getcert list-cas [options]

## Description

The *getcert* tool issues requests to a org.fedorahosted.certmonger service on behalf of the invoking user. It can ask the service to begin enrollment, optionally generating a key pair to use, it can ask the service to begin monitoring a certificate in a specified location for expiration, and optionally to refresh it when expiration nears, it can list the set of certificates that the service is already monitoring, or it can list the set of CAs that the service is capable of using.

If no command is given as the first command-line argument, *getcert* will print short usage information for each of its functions.

## Common Arguments

All commands can take either the **-s** or **-S** arguments, which instruct *getcert* to contact the org.fedorahosted.certmonger service on the session or system bus, respectively. By default, *getcert* consults the org.fedorahosted.certmonger service attached to the system bus.

## Bugs

Please file tickets for any that you find at [https://fedorahosted.org/certmonger/](https://fedorahosted.org/certmonger/)

## See Also

***[certmonger](https://linux.die.net/man/8/certmonger)** (8) **[getcert-list](https://linux.die.net/man/1/getcert-list)** (1) **[getcert-list-cas](https://linux.die.net/man/1/getcert-list-cas)** (1) **[getcert-request](https://linux.die.net/man/1/getcert-request)** (1) **[getcert-resubmit](https://linux.die.net/man/1/getcert-resubmit)** (1) **[getcert-start-tracking](https://linux.die.net/man/1/getcert-start-tracking)** (1) **[getcert-stop-tracking](https://linux.die.net/man/1/getcert-stop-tracking)** (1) **[certmonger-certmaster-submit](https://linux.die.net/man/8/certmonger-certmaster-submit)** (8) **[certmonger-ipa-submit](https://linux.die.net/man/8/certmonger-ipa-submit)** (8)*

## Referenced By

**[certmonger-dogtag-ipa-renew-agent-submit](https://linux.die.net/man/8/certmonger-dogtag-ipa-renew-agent-submit)** (8)