---
title: "euare-useruploadpolicy(1): PutUserPolicy - Linux man page"
source: "https://linux.die.net/man/1/euare-useruploadpolicy"
---

# euare-useruploadpolicy(1) - Linux man page

## Name

euca2ools - PutUserPolicy

## Synopsis

**euare-useruploadpolicy** [ *options* ]

## Description

PutUserPolicy

## Options

**-h** , **--help**
: show this help message and exit

**-u** USER_NAME, **--user-name** = *USER_NAME*
: Name of the User to associate the policy with.

**-p** POLICY_NAME, **--policy-name** = *POLICY_NAME*
: Name of the policy document.

**-o** POLICY_CONTENT, **--policy-content** = *POLICY_CONTENT*
: The content of policy document.

**-f** POLICY_DOCUMENT, **--policy-document** = *POLICY_DOCUMENT*
: The policy document as a file.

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