---
title: "glint(4): GLINT/Permedia video driver - Linux man pagetemu"
source: "https://linux.die.net/man/4/glint"
---

# glint(4) - Linux man page

## Name

glint - GLINT/Permedia video driver

## Synopsis

```
Section "Device"
  Identifier "  devname  "
  Driver "glint"
   ...
 EndSection
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPxYXvzXndSFDwBG4X8qAl0&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRQ4wxcWH-lLZ2R8X8HzKjC4kNN-OAOfyEpoYBe2u1gyfyM0rXOdIK7xguWc_x5ORreHulhi7sQFiczEcMoPdEi5zWKWQ)

**glint** is an Xorg driver for 3Dlabs & Texas Instruments GLINT/Permedia based video cards. The driver is rather fully accelerated, and provides support for the following framebuffer depths: 8, 15 (may give bad results with FBDev support), 16, 24 (32 bpp recommended, 24 bpp has problems), 30, and an 8+24 overlay mode.

## Supported Hardware

The **glint** driver supports 3Dlabs (GLINT MX, GLINT 500TX, GLINT 300SX, GLINT GAMMA, GLINT DELTA, GLINT GAMMA2, Permedia, Permedia 2, Permedia 2v, Permedia 3, R3, R4) and Texas Instruments (Permedia, Permedia 2) chips.

## Configuration Details

Please refer to **[xorg.conf](https://linux.die.net/man/5/xorg.conf)** (5) for general configuration details. This section only covers configuration details specific to this driver.

The driver auto-detects the chipset type, but the following **ChipSet** names may optionally be specified in the config file **"Device"** section, and will override the auto-detection:

: "ti_pm2", "ti_pm", "r4", "pm3", "pm2v", "pm2", "pm", "300sx", "500tx", "mx", "gamma", "gamma2", "delta"

The driver will try to auto-detect the amount of video memory present for all chips. If it's not detected correctly, the actual amount of video memory should be specified with a **VideoRam** entry in the config file **"Device"** section.

Additionally, you may need to specify the bus ID of your card with a **BusID** entry in the config file **"Device"** section, especially with FBDev support.

The following driver **Options** are supported:
**Option "UseFlatPanel" "** *boolean* **"**
: Enable the FlatPanel feature on the Permedia3. Default: off.

**Option "SWCursor" "** *boolean* **"**
: Enable or disable the SW cursor. Default: off. This option disables the **HWCursor** option and vice versa.

**Option "NoAccel" "** *boolean* **"**
: Disable or enable acceleration. Default: acceleration is enabled.

**Option "Overlay"**
: Enable 8+24 overlay mode. Only appropriate for depth 24, 32 bpp. ( **Note:** This hasn't been tested with FBDev support and probably won't work.) Recognized values are: "8,24", "24,8". Default: off.

**Option "PciRetry" "** *boolean* **"**
: Enable or disable PCI retries. ( **Note:** This doesn't work with Permedia2 based cards for Amigas.) Default: off.

**Option "ShadowFB" "** *boolean* **"**
: Enable or disable use of the shadow framebuffer layer. ( **Note:** This disables hardware acceleration.) Default: off.

**Option "UseFBDev" "** *boolean* **"**
: Enable or disable use of an OS-specific fb interface (which is not supported on all OSs). See **[fbdevhw](https://linux.die.net/man/4/fbdevhw)** (4) for further information. Default: off.

**Option "BlockWrite" "** *boolean* **"**
: Enable or disable block writes for the various Permedia 2 chips. This improves acceleration in general, but disables it for some special cases. Default: off.

**Option "FireGL3000" "** *boolean* **"**
: If you have a card of the same name, turn this on. Default: off.

The Permedia 2 xv driver supports some additional options:
**Option "Device" "** *string* **"**
: A path to the Permedia 2 kernel driver. This is required for Xv support.

**Option "InputBuffers" "** *integer* **"**
: Sets the number of buffers for incoming data. Minimum of 1, max of 2.

**Option "InputFramesPerSec" "** *integer* **"**
: Expected frames per second for incoming data.

**Option "InputEncoding" "** *string* **"**
: The encoding that input data will have.

**Option "OutputBuffers" "** *integer* **"**
: This should probably set the number of buffers for outgoing data. It actually does nothing.

**Option "OutputFramesPerSec" "** *integer* **"**
: Expected frames per second for outgoing data.

**Option "OutputEncoding" "** *string* **"**
: The encoding to put output data in.

## See Also

**[xorg](https://linux.die.net/man/1/xorg)** (1), **[xorg.conf](https://linux.die.net/man/5/xorg.conf)** (5), **[xserver](https://linux.die.net/man/1/xserver)** (1), **[x](https://linux.die.net/man/7/x)** (7)

## Authors

Authors include: Alan Hourihane, Dirk Hohndel, Stefan Dirsch, Michel Dänzer, Sven Luther