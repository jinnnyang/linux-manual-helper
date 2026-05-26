---
title: certmaster-getcert(1) - Linux man page
source: "https://linux.die.net/man/1/certmaster-getcert"
---

# certmaster-getcert(1) - Linux man page

## Name

certmaster-getcert

## Synopsis

certmaster-getcert request [options]  
certmaster-getcert resubmit [options]  
certmaster-getcert start-tracking [options]  
certmaster-getcert stop-tracking [options]  
certmaster-getcert list [options]  
certmaster-getcert list-cas [options]

## Description

The *certmaster-getcert* tool issues requests to a org.fedorahosted.certmonger service on behalf of the invoking user. It can ask the service to begin enrollment, optionally generating a key pair to use, it can ask the service to begin monitoring a certificate in a specified location for expiration, and optionally to refresh it when expiration nears, it can list the set of certificates that the service is already monitoring, or it can list the set of CAs that the service is capable of using.

If no command is given as the first command-line argument, *ipa-getcert* will print short usage information for each of its functions.

The *certmaster-getcert* tool behaves identically to the generic *getcert* tool when it is used with the **-c *certmaster*** option.

## Bugs

Please file tickets for any that you find at [https://fedorahosted.org/certmonger/](https://fedorahosted.org/certmonger/)

## See Also

***[certmonger](https://linux.die.net/man/8/certmonger)** (8) **[getcert-list](https://linux.die.net/man/1/getcert-list)** (1) **[getcert-list-cas](https://linux.die.net/man/1/getcert-list-cas)** (1) **[getcert-request](https://linux.die.net/man/1/getcert-request)** (1) **[getcert-resubmit](https://linux.die.net/man/1/getcert-resubmit)** (1) **[getcert-start-tracking](https://linux.die.net/man/1/getcert-start-tracking)** (1) **[getcert-stop-tracking](https://linux.die.net/man/1/getcert-stop-tracking)** (1) **[certmonger-certmaster-submit](https://linux.die.net/man/8/certmonger-certmaster-submit)** (8) **[certmonger-ipa-submit](https://linux.die.net/man/8/certmonger-ipa-submit)** (8)*