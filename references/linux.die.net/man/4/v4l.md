---
title: "v4l(4): video4linux driver - Linux man page"
source: "https://linux.die.net/man/4/v4l"
---

# v4l(4) - Linux man page

## Name

v4l - video4linux driver

## Synopsis

```
Section Module  ...
  Load v4lEndSection
```

## Description

**v4l** is an Xorg driver for video4linux cards. It provides a Xvideo extension port for video overlay. Just add the driver to the module list within the module section of your xorg.conf file if you want to use it. There are no config options.

Note that the extmod module is also required for the Xvideo support (and lots of other extensions too).

## Supported Hardware

The **v4l** driver works with every piece of hardware which is supported by a video4linux (kernel-) device driver and is able to handle video overlay.

bt848/bt878-based TV cards are the most popular hardware these days.

## Configuration Details

Please refer to ***[xorg.conf](https://linux.die.net/man/5/xorg.conf)** (5)* for general configuration details. This section only covers configuration details specific to this driver.

## See Also

***[xorg](https://linux.die.net/man/1/xorg)** (1)* , ***[xorg.conf](https://linux.die.net/man/5/xorg.conf)** (5)* , ***xorgconfig** (1)* , ***[xserver](https://linux.die.net/man/1/xserver)** (1)* , ***[x](https://linux.die.net/man/7/x)** (7)*

## Authors

Authors include: Gerd Knorr <[kraxel@bytesex.org](mailto:kraxel@bytesex.org)>