---
title: brcm_iscsiuio(8) - Linux man page
source: "https://linux.die.net/man/8/brcm_iscsiuio"
---

# brcm_iscsiuio(8) - Linux man page

## Name

brcm_iscsiuio - Broadcom iSCSI UserSpace I/O driver

## Synopsis

**brcm_iscsiuio** [ **-d** -f **-v** ]

## Description

brcm_iscsiuio is the UserSpace I/O driver for the Broadcom NetXtreme II BCM5706/5708/5709 series PCI/PCI-X Gigabit Ethernet Network Interface Card (NIC) and for the Broadcom NetXtreme II BCM57710/57711/570711E series PCI-E 10 Gigabit Ethernet Network Interface Card. The driver has been tested on 2.6.28 kernels and above.

Refer to the README.TXT from the driver package on how to compile and install the driver.

Refer to various Linux documentations on how to configure network protocol and address.

## Driver Dependencies

## Parameters

There are very few parameters when running this application.

**-d** *<debug* **level>**
: This is to enable debug mode where debug messages will be sent to stdout The following debug modes are supported

> DEBUG 4 - Print all messages
> 
> INFO 3 - Print messages needed to follow the uIP code (default)
> 
> WARN 2 - Print warning messages
> 
> ERROR 1 - Only print critical errors

**-f**
: This is to enable forground mode so that this application doesn't get sent into the background.

**-v**
: This is to print the version.

**-p** *<pidfile>*
: Use pidfile (default /var/run/brcm_iscsiuio.pid )

**-h**
: Display this help and exit.

## Author

Benjamin Li - [benli@broadcom.com](mailto:benli@broadcom.com)