---
title: "xcam(1): graphical camera frontend for SANE - Linux man pagetemu"
source: "https://linux.die.net/man/1/xcam"
---

# xcam(1) - Linux man page

## Name

xcam - a graphical camera frontend for SANE

## Synopsis

**xcam** [ **--buffer** | **-B** ] [ **--version** | **-V** ] [ **--help** | **-h** ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELZgjnkKRLobm_tERenrLe8&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/ce05a21b5e54419d92b5154c020d5473-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/ce05a21b5e54419d92b5154c020d5473-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQBWKAwa6bJSG4oFRgDaUsMSatvLV0fEKM4XpHdu1SqeP8L01X25WghuzYOA7etVam3qcYYZqG0EELWSzolX-tQsN_8Ew)

**xcam** provides a graphical user-interface to control an image acquisition device such as a flatbed scanner or a camera. It allows scanning invidual images and can be invoked directly from the command-line.

**xcam** acts as a stand-alone program that saves acquired images in a suitable PNM format (PBM for black-and-white images, PGM for grayscale images, and PPM for color images).

**xcam** accesses image acquisition devices through the SANE (Scanner Access Now Easy) interface. The list of available devices depends on installed hardware and configuration.

**xcam** presents a menu listing of all known and available devices.

## Options

If the **--Buffer (-B)** option is given, **xcam** will use a 1024 kByte input buffer instead of the default 32 kByte.

If the **--version (-V)** option is given, **xcam** will output its version number.

The **--help (-h) xcam** flag prints a short summary of options.

**SANE_DEBUG_XCAM**
: 
  This environment variable controls the debug level xscanimage. Higher debug levels increase the verbosity of the output.
  
  Value Descsription 0 print fatal errors 1 print errors 2 print warnings 3 print information messages 4 print everything
  
  Example: SANE_DEBUG_XCAM=3

## Files

*$HOME/.sane/xcam/devicename.rc*

: For each device, there is one rc-file that holds the saved settings for that particular device. Normally, this file should not be manipulated directly. Instead, the user should use the **xcam** interface to select appropriate values and then save the device settings using the "Preferences->Save as default settings" menubar entry.

## See Also

**[sane](https://linux.die.net/man/7/sane)** (7), **xscanimage** (1), **[scanimage](https://linux.die.net/man/1/scanimage)** (1), **[sane-dll](https://linux.die.net/man/5/sane-dll)** (5) and the backend manpages

## Author

David Mosberger-Tang

Gerard Klaver (2005 update)

## Referenced By

**[sane-stv680](https://linux.die.net/man/5/sane-stv680)** (5), **[sane-v4l](https://linux.die.net/man/5/sane-v4l)** (5), **[saned](https://linux.die.net/man/1/saned)** (1), **[saned](https://linux.die.net/man/8/saned)** (8), **[scanimage-perl](https://linux.die.net/man/1/scanimage-perl)** (1), **[scanimage.pl](https://linux.die.net/man/1/scanimage.pl)** (1)