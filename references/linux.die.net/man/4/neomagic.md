---
title: "neomagic(4): Neomagic video driver - Linux man pagetemu"
source: "https://linux.die.net/man/4/neomagic"
---

# neomagic(4) - Linux man page

## Name

neomagic - Neomagic video driver

## Synopsis

```
Section Device  Identifier devname  Driver neomagic  ...
EndSection
```

## Description

**neomagic** is an Xorg driver for the Neomagic graphics chipsets found in many laptop computers.

## Supported Hardware

**neomagic** supports the following chipsets:

MagicGraph 128 (NM2070)
MagicGraph 128V (NM2090)
MagicGraph 128ZV (NM2093)
MagicGraph 128ZV+ (NM2097)
MagicGraph 128XD (NM2160)
MagicGraph 256AV (NM2200)
MagicGraph 256AV+ (NM2230)
MagicGraph 256ZX (NM2360)
MagicGraph 256XL+ (NM2380)

The driver supports depths 8, 15, 16 and 24 for all chipsets except the NM2070 which does not support depth 24. All depths are accelerated except for depth 24 which is only accelerated on NM2200 and newer models. All visuals are supported in depth 8. TrueColor and DirectColor visuals are supported in the other depths.

## Configuration Details

Please refer to ***xorg.conf** (5x)* for general configuration details. This section only covers configuration details specific to this driver.

The following driver **Options** are supported

**Option NoAccel** *boolean*
: Disable or enable acceleration. Default: acceleration is enabled.

**Option SWCursor** *boolean*
: Disable or enable software cursor. Default: software cursor is disable and a hardware cursor is used.

**Option PCIBurst** *boolean*
: Disable or enable PCI burst modes. Default: enabled.

**Option Rotate CW**
**Option Rotate CCW**
: Rotate the display clockwise or counterclockwise. This mode is unaccelerated. Default: no rotation.

**Option ShadowFB** *boolean*
: Enable or disable use of the shadow framebuffer layer. Default: off.

**Option OverlayMem** *integer*
: Reserve the given amount of memory (in bytes) for the XVideo overlay. On boards with limited memory, display of large XVideo buffers might fail due to insufficient available memory. Using this option solves the problem at the expense of reducing the memory available for other operations. For full-resolution DVDs, 829440 bytes (720x576x2) are necessary.

**Note**  
On some laptops using the 2160 chipset (MagicGraph 128XD) the following options are needed to avoid a lock-up of the graphic engine:

```
Option "XaaNoScanlineImageWriteRect"
Option "XaaNoScanlineCPUToScreenColorExpandFill"
```

## See Also

***Xorg** (1x)* , ***xorg.conf** (5x)* , ***xorgconfig** (1x)* , ***Xserver** (1x)* , ***X** (7x)*

## Authors

Authors include: Jens Owen, Kevin E. Martin, and also Egbert Eich, Mark Vojkovich, Alan Hourihane.

## Referenced By

**[xorg](https://linux.die.net/man/1/xorg)** (1), **[xorg.conf](https://linux.die.net/man/5/xorg.conf)** (5) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEH0nvyG-Q3mo8ASVoB1Jy3c&pixel=true) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQhRspB3vu_ZAHrPz4DViXPY2afP_z_DI0fFZX_mBFSMXQj3anOo1fP8Xao1NMT9RnuRL_HsYbCcnNwqEvWVr3hlGba9Q)