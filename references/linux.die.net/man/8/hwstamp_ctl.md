---
title: hwstamp_ctl(8) - Linux man page
source: "https://linux.die.net/man/8/hwstamp_ctl"
---

# hwstamp_ctl(8) - Linux man page

## Name

hwstamp_ctl - set time stamping policy at the driver level

## Synopsis

**hwstamp_ctl -i** *interface* [ **-r** *rx-filter* ] [ **-t** *tx-type* ]

## Description

**hwstamp_ctl** is a program used to set the hardware time stamping policy at the network driver level with the **SIOCSHWTSTAMP** ***[ioctl](https://linux.die.net/man/2/ioctl)** (2)* . The *tx-type* and *rx-filter* values are hints to the driver what it is expected to do. If the requested fine-grained filtering for incoming packets is not supported, the driver may time stamp more than just the requested types of packets.

This program is a debugging tool. The ***[ptp4l](https://linux.die.net/man/8/ptp4l)** (8)* program does not need this program to function, it will set the policy automatically as appropriate.

## Options

**-i** *interface*
: Specify the network interface of which the policy should be changed.

**-r** *rx-filter*
: Specify which types of incoming packets should be time stamped, *rx-filter* is an integer value.

**-t** *tx-type*
: Enable or disable hardware time stamping for outgoing packets, *tx-type* is an integer value.

**-h**
: Display a help message and list of possible values for *rx-filter* and *tx-type* .

## See Also

***[ioctl](https://linux.die.net/man/2/ioctl)** (2)* , ***[ptp4l](https://linux.die.net/man/8/ptp4l)** (8)*