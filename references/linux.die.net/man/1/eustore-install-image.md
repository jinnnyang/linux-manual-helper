---
title: eustore-install-image(1) - Linux man page
source: "https://linux.die.net/man/1/eustore-install-image"
---

# eustore-install-image(1) - Linux man page

## Name

euca2ools - downloads and installs images from Eucalyptus.com

## Synopsis

**eustore-install-image** [ *options* ]

## Description

downloads and installs images from Eucalyptus.com

## Options

**-h** , **--help**
: show this help message and exit

**-i** IMAGE_NAME, **--image_name** = *IMAGE_NAME*
: name of image to install

**-t** TARBALL, **--tarball** = *TARBALL*
: name local image tarball to install from

**-s** DESCRIPTION, **--description** = *DESCRIPTION*
: description of image, mostly used with **-t** option

**-a** ARCHITECTURE, **--architecture** = *ARCHITECTURE*
: i386 or x86_64, mostly used with **-t** option

**-p** PREFIX, **--prefix** = *PREFIX*
: prefix to use when naming the image, mostly used with **-t** option

**-b** BUCKET, **--bucket** = *BUCKET*
: specify the bucket to store the images in

**-k** KERNEL_TYPE, **--kernel_type** = *KERNEL_TYPE*
: specify the type you're using [xen|kvm]

**-d** DIR, **--dir** = *DIR*
: specify a temporary directory for large files

**--kernel** = *KERNEL*
: Override bundled kernel with one already installed

**--ramdisk** = *RAMDISK*
: Override bundled ramdisk with one already installed

**-y** , **--yes**
: Answer "yes" to questions during install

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