---
title: "wvdialconf(1): build config file for wvdial - Linux man page"
source: "https://linux.die.net/man/1/wvdialconf"
---

# wvdialconf(1) - Linux man page

## Name

wvdialconf - build a configuration file for ***[wvdial](https://linux.die.net/man/1/wvdial)** (1)*

## Synopsis

**wvdialconf** */etc/wvdial.conf*

## Description

**wvdialconf** detects your modem, its maximum baud rate, and a good initialization string and generates or updates the ***[wvdial](https://linux.die.net/man/1/wvdial)** (1)* configuration file based on this information.

**wvdialconf** is completely non-interactive. You still need to edit */etc/wvdial.conf* to specify the phone number, login name, and password of your internet account in order for ***[wvdial](https://linux.die.net/man/1/wvdial)** (1)* to work.

It is safe to run **wvdialconf** if a configuration file already exists. In that case, only the *Modem* , *Baud* , *Init* , and *Init2* options are changed in the *[Dialer Defaults]* section, and only if autodetection is successful.

## Bugs

We're willing to entertain the possibility. Let us know if you have any problems by sending an e-mail to **<[wvdial-list@lists.nit.ca](mailto:wvdial-list@lists.nit.ca)>** .

## Diagnostics

An exit status of 0 means that a modem was detected and the configuration file was updated successfully.

Any other value means that something went wrong and the configuration file was unchanged.

## Authors

Dave Coombs and Avery Pennarun for Net Integration Technologies.

## See Also

***[wvdial](https://linux.die.net/man/1/wvdial)** (1)* , ***[wvdial.conf](https://linux.die.net/man/5/wvdial.conf)** (5)* .