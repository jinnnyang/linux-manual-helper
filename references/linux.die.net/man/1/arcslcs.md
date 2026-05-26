---
title: arcslcs(1) - Linux man page
source: "https://linux.die.net/man/1/arcslcs"
---

# arcslcs(1) - Linux man page

## Name

arcslcs - ARC Credentials short-lived credential generation utility

## Synopsis

**arcslcs** [ *OPTION* ]

## Description

arcslcs generates short-lived credential based on the credential to IdP in SAML2SSO profile (normally the username/password to Shibboleth IdP).

## Options

**-d**
: level of information printed. Possible values are DEBUG, VERBOSE, INFO, WARNING, ERROR and FATAL.

**-S**
: url of SLCS (short-lived credential service) Service. e.g. https://127.0.0.1:60000/slcs

**-I**
: the name of IdP. e.g. [https://idp.testshib.org/idp/shibboleth](https://idp.testshib.org/idp/shibboleth)

**-U**
: user account to IdP

**-P**
: password for user account to IdP

**-Z**
: size of the private key, default is 1024

**-K**
: passphrase for protecting the private key, if not set, the private key file will not be protected by passphrase

**-L**
: life time of the credential, starting with current time, unit is hour

**-D**
: store directory of the credential

**-z**
: configuration file of the client, default is ~/.arc/client.conf

**-h**
: prints short usage description

If not specified location of certificate, key and certificate path will be taken from content of environment variables X509_USER_CERT, X509_USER_KEY, if these environment also have not been set, then ~/.globus will be used

## Reporting Bugs

Report bugs to [http://bugzilla.nordugrid.org/](http://bugzilla.nordugrid.org/)

## Environment Variables

**ARC_LOCATION**
: The location where ARC is installed can be specified by this variable. If not specified the install location will be determined from the path to the command being executed, and if this fails a WARNING will be given stating the location which will be used.

**ARC_PLUGIN_PATH**
: The location of ARC plugins can be specified by this variable. Multiple locations can be specified by separating them by : (; in Windows). The default location is **$ARC_LOCATION** /lib/arc (\ in Windows).

## Copyright

APACHE LICENSE

Version 2.0

## Files

## Author

Weizhong Qiang <[weizhong.qiang@fys.uio.no](mailto:weizhong.qiang@fys.uio.no)>