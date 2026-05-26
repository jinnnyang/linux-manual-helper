---
title: "icc2ps(1): little cms PostScript converter - Linux man page"
source: "https://linux.die.net/man/1/icc2ps"
---

# icc2ps(1) - Linux man page

## Name

icc2ps - little cms PostScript converter.

## Synopsis

**icc2ps** [ *options* ]

## Description

lcms is a standalone CMM engine, which deals with the color management. It implements a fast transformation between ICC profiles. **icc2ps** is little cms PostScript converter.

## Options

**-b**

Black point compensation (CRD only).
**-i** *profile*
: Input profile: Generates Color Space Array (CSA).

**-o** *profile*
: Output profile: Generates Color Rendering Dictionary(CRD).

**-t <0,1,2,3>**
: Intent (0=Perceptual, 1=Colorimetric, 2=Saturation, 3=Absolute).

**-u**

Do NOT generate resource name on CRD.

## Notes

For suggestions, comments, bug reports etc. send mail to [info@littlecms.com](mailto:info@littlecms.com).

## See Also

**[jpegicc](https://linux.die.net/man/1/jpegicc)** (1), **[tifficc](https://linux.die.net/man/1/tifficc)** (1), **[icclink](https://linux.die.net/man/1/icclink)** (1), **icctrans** (1), **[wtpt](https://linux.die.net/man/1/wtpt)** (1)

## Author

This manual page was written by Shiju p. Nair <[shiju.p@gmail.com](mailto:shiju.p@gmail.com)>, for the Debian project.