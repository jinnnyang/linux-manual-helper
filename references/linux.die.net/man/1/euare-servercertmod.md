---
title: "euare-servercertmod(1): UpdateServerCertificate - Linux man page"
source: "https://linux.die.net/man/1/euare-servercertmod"
---

# euare-servercertmod(1) - Linux man page

## Name

euca2ools - UpdateServerCertificate

## Synopsis

**euare-servercertmod** [ *options* ]

## Description

UpdateServerCertificate

## Options

**-h** , **--help**
: show this help message and exit

**-s** SERVER_CERTIFICATE_NAME, **--server-certificate-name** = *SERVER_CERTIFICATE_NAME*
: The name of the server certificate that you want to

update.
**-n** NEW_PATH, **--new-path** = *NEW_PATH*
: The new path for the server certificate. Include this

only if you are updating the server certificate's
: path.

**--new-server-certificate-name** = *NEW_SERVER_CERTIFICATE_NAME*
: The new name for the server certificate. Include this

only if you are updating the server certificate's
: name.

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