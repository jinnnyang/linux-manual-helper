---
title: "euare-accountuploadpolicy(1): PutAccountPolicy - Linux man page"
source: "https://linux.die.net/man/1/euare-accountuploadpolicy"
---

# euare-accountuploadpolicy(1) - Linux man page

## Name

euca2ools - PutAccountPolicy

## Synopsis

**euare-accountuploadpolicy** [ *options* ]

## Description

PutAccountPolicy

## Options

**-h** , **--help**
: show this help message and exit

**-a** ACCOUNT_NAME, **--account-name** = *ACCOUNT_NAME*
: Name of the account to associate the policy with.

**-p** POLICY_NAME, **--policy-name** = *POLICY_NAME*
: Name of the policy document.

**-o** POLICY_CONTENT, **--policy-content** = *POLICY_CONTENT*
: The policy document content.

**-f** POLICY_DOCUMENT, **--policy-document** = *POLICY_DOCUMENT*
: The policy document as file.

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