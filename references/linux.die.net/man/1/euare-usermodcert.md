---
title: "euare-usermodcert(1): UpdateSigningCertificate - Linux man page"
source: "https://linux.die.net/man/1/euare-usermodcert"
---

# euare-usermodcert(1) - Linux man page

## Name

euca2ools - UpdateSigningCertificate

## Synopsis

**euare-usermodcert** [ *options* ]

## Description

UpdateSigningCertificate

## Options

**-h** , **--help**
: show this help message and exit

**-u** USER_NAME, **--user-name** = *USER_NAME*
: Name of the User the signing certificate belongs to.

**-c** CERTIFICATE_ID, **--certificate-id** = *CERTIFICATE_ID*
: The ID of the signing certificate you want to update.

**-s** STATUS, **--status** = *STATUS*
: The status you want to assign to the certificate.

Active means the certificate can be used for API calls
: to AWS, while Inactive means the certificate cannot be used.

**--delegate** = *DELEGATE*
: [Eucalyptus extension] Process this command as if the administrator of the specified account had run it. This option is only usable by cloud administrators.

Standard Options:
**-D** , **--debug**
: Turn on all debugging output

**--debugger**
: Enable interactive debugger on error

**-U** URL, **--url** = *URL*
: Override service URL with value provided

**--region** = *REGION*
: Name of the region to connect to

**-I** ACCESS_KEY_ID, **--access-key-id** = *ACCESS_KEY_ID*
: Override access key value

**-S** SECRET_KEY, **--secret-key** = *SECRET_KEY*
: Override secret key value

**--version**
: Display version string