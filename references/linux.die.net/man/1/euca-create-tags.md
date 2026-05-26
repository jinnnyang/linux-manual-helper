---
title: euca-create-tags(1) - Linux man page
source: "https://linux.die.net/man/1/euca-create-tags"
---

# euca-create-tags(1) - Linux man page

## Name

euca2ools - Adds or overwrites one or more tags for the specified resource or resources

## Description

Adds or overwrites one or more tags for the

specified resource or resources

euca-create-tags **--tag** <tag> [-a, **--access-key** <access_key> ][-s, **--secret-key**

<secret_key> ][--config <config_path>
: ][--debug][--debugger][-h, **--help][--region** <region_name> ][-U, **--url** <url> ][--version][--euca-auth] resource_id

REQUIRED PARAMETERS

**--tag**
: The key and optional value, separated by = sign.

resource_id
: The resource you want to tag.

OPTIONAL PARAMETERS

**-a** ,--access-key
: User's Access Key ID.

**-s** ,--secret-key
: User's Secret Key.

**--config**
: Read credentials and cloud settings from the specified config file (defaults to $HOME/.eucarc or /etc/euca2ools/eucarc).

**--debug**
: Turn on debugging output.

**--debugger**
: Enable interactive debugger on error

**-h** ,--help
: Display this help message.

**--region**
: region to direct requests to

**-U** ,--url
: URL of the Cloud to connect to.

**--version**
: Display the version of this tool.

**--euca-auth**
: Use NC authentication mode