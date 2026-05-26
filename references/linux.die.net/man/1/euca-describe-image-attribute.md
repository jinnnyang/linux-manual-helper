---
title: "euca-describe-image-attribute(1): image attribs - Linux man page"
source: "https://linux.die.net/man/1/euca-describe-image-attribute"
---

# euca-describe-image-attribute(1) - Linux man page

## Name

euca2ools - Show image attributes.

## Description

Show image attributes.

euca-describe-image-attribute [-a, **--access-key** <access_key> ][-s, **--secret-key**

<secret_key> ][--config <config_path>
: ][--debug][--debugger][-h, **--help][--region** <region_name> ][-U, **--url** <url> ][--version ][--euca-auth][-B, **--block-device-mapping][-l** , **--launch-permission][-p** , **--productcode][--kernel][--ramdisk]** image_id

REQUIRED PARAMETERS

image_id
: unique identifier for the image that you want to retrieve the attributes for.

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

**-B** ,--block-device-mapping
: show block device mapping.

**-l** ,--launch-permission
: show launch permissions.

**-p** ,--product-code
: show the product codes associated with the image.

**--kernel**
: show the kernel id associated with the image.

**--ramdisk**
: show the ramdisk id associated with the image.