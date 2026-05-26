---
title: euca-download-bundle(1) - Linux man page
source: "https://linux.die.net/man/1/euca-download-bundle"
---

# euca-download-bundle(1) - Linux man page

## Name

euca2ools - Downloads a bundled image from a bucket.

## Description

Downloads a bundled image from a bucket.

euca-download-bundle **-b** , **--bucket** <bucket> [-a, **--access-key** <access_key> ][-s,

**--secret-key** <secret_key> ][--config <config_path>
: ][--debug][--debugger][-h, **--help][--region** <region_name> ][-U, **--url** <url> ][--version][--euca-auth][-m, **--manifest** <manifest_path> ][-p, **--prefix** <prefix> ][-d, **--directory** <directory> ]

REQUIRED PARAMETERS

**-b** ,--bucket
: Name of the bucket to upload to.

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

**-m** ,--manifest
: Path to the manifest file for bundled image.

**-p** ,--prefix
: Prefix used to identify the image in the bucket

**-d** ,--directory
: The directory to download the parts to.