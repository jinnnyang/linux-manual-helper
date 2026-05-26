---
title: wpa_passphrase(8) - Linux man page
source: "https://linux.die.net/man/8/wpa_passphrase"
---

# wpa_passphrase(8) - Linux man page

## Name

wpa_passphrase - Generate a WPA PSK from an ASCII passphrase for a SSID

## Synopsis

**wpa_passphrase** [ ***ssid*** ] [ ***passphrase*** ]

## Overview

**wpa_passphrase** pre-computes PSK entries for network configuration blocks of a *wpa_supplicant.conf* file. An ASCII passphrase and SSID are used to generate a 256-bit PSK.

## Options

**ssid**
: The SSID whose passphrase should be derived.

**passphrase**
: The passphrase to use. If not included on the command line, passphrase will be read from standard input.

## See Also

***[wpa_supplicant.conf](https://linux.die.net/man/5/wpa_supplicant.conf)** (5) **[wpa_supplicant](https://linux.die.net/man/8/wpa_supplicant)** (8)*

## Legal

wpa_supplicant is copyright (c) 2003-2007, Jouni Malinen <[j@w1.fi](mailto:j@w1.fi)> and contributors. All Rights Reserved.

This program is dual-licensed under both the GPL version 2 and BSD license. Either license may be used at your option.