---
title: "euare-userlistcerts(1): ListSigningCertificates - Linux man page"
source: "https://linux.die.net/man/1/euare-userlistcerts"
---

# euare-userlistcerts(1) - Linux man page

## Name

euca2ools - ListSigningCertificates

## Synopsis

**euare-userlistcerts** [ *options* ]

## Description

ListSigningCertificates

## Options

**-h** , **--help**
: show this help message and exit

**-u** USER_NAME, **--user-name** = *USER_NAME*
: The name of the User.

**-v** , **--verbose**
: Causes output to include the certificate body

**-m** MARKER, **--marker** = *MARKER*
: Use this only when paginating results, and only in a

subsequent request after you've received a response
: where the results are truncated. Set it to the value of the Marker element in the response you just received.

**--max-items** = *MAX_ITEMS*
: Use this only when paginating results to indicate the

maximum number of certificate IDs you want in the
: response. If there are additional certificate IDs beyond the maximum you specify, the IsTruncated response element is true.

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