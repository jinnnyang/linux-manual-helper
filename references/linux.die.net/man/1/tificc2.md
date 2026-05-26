---
title: tificc2(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/tificc2"
---

# tificc2(1) - Linux man page

## Name

tifficc - little cms ICC profile applier for TIFF.

## Synopsis

**tifficc** [ *options* ] *input.tif output.tif*

## Description

lcms is a standalone CMM engine, which deals with the color management. It implements a fast transformation between ICC profiles. **tifficc** is little cms ICC profile applier for TIFF.

## Options

**-a**

Handle channels > 4 as alpha.

**-b**

Black point compensation.
**-c <0,1,2,3>**
: Precalculates transform. (0=Off, 1=Normal, 2=Hi-res, 3=LoRes) [defaults to 1]

**-e**

Embed destination profile.

**-g**

Marks out-of-gamut colors on softproof.
**-h <0,1,2>**
: Show summary of options and examples.

**-i profile**
: Input profile (defaults to sRGB).

**-k <0..400>**
: Ink-limiting in % (CMYK only).

**-l profile**
: Transform by device-link profile.

**-m <0,1,2,3>**
: SoftProof intent.

**-n**

Ignore embedded profile on input.
**-p** *profile*
: Soft proof profile.

**-o** *profile*
: Output profile (defaults to sRGB).

**-s** *profile*
: Save embedded profile as <new profile>

**-t <0,1,2,3>**
: Intent (0=Perceptual, 1=Colorimetric, 2=Saturation, 3=Absolute).

**-v**

Verbose.

**-w**

Wide output (generates 16 bps tiff).
You can also use following builtins
: *Lab - CIE Lab D50 based *XYZ - XYZ *adobe1998RBB - AdobeRGB *colormatchrgb - ColorMatch RGB *applergb - Apple RGB

## Examples

```
To color correct from scanner to sRGB:
```

tifficc -iscanner.icm in.tif out.tif

To convert from monitor1 to monitor2:

tifficc -imon1.icm -omon2.icm in.tif out.tif

To make a CMYK separation:

tifficc -oprinter.icm inrgb.tif outcmyk.tif

To recover sRGB from a CMYK separation:

tifficc -iprinter.icm incmyk.tif outrgb.tif

To convert from CIELab TIFF to sRGB

tifficc -iTiffLab8Spac.icm in.tif out.tif

## Notes

For suggestions, comments, bug reports etc. send mail to [info@littlecms.com](mailto:info@littlecms.com).

## See Also

**[jpegicc](https://linux.die.net/man/1/jpegicc)** (1), **[icc2ps](https://linux.die.net/man/1/icc2ps)** (1), **[icclink](https://linux.die.net/man/1/icclink)** (1), **icctrans** (1), **[wtpt](https://linux.die.net/man/1/wtpt)** (1)

## Author

This manual page was originally written by Shiju p. Nair <[shiju.p@gmail.com](mailto:shiju.p@gmail.com)>, for the Debian project. Modified by Marti Maria to reflect further changes.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEH_0Wyts1E3KUMVA9JpBFTA&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTkB8THENgFy5T-pZ_yCpTS3_XKAKF7Dxpd2xT3ab5-4nv5azH8bwnXqt_5zh2HJ3aMWqwjlCmzYsRD3JXD2w_10gvQQw)