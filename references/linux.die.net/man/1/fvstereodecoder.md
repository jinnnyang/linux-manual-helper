---
title: fvstereodecoder(1) - Linux man page
source: "https://linux.die.net/man/1/fvstereodecoder"
---

# fvstereodecoder(1) - Linux man page

## Name

fvstereodecoder - FireVision stereo image decoder

## Synopsis

```
fvstereodecoder   directory
```

## Description

This program reads in all FireVision raw files of the specified *directory* . It assumes Bumblebee stereo camera images in these files and converts them to YUV422 planar color images. These are then written side by side into a JPEG file.

## Examples

**fvstereodecoder imagedir**

: Decode all raw images in imagedir.

## See Also

**[fawkes](https://linux.die.net/man/8/fawkes)** (8)

## Author

Written by Tim Niemueller <[niemueller@kbsg.rwth-aachen.de](mailto:niemueller@kbsg.rwth-aachen.de)>

## Documentation

Documentation by Tim Niemueller <[niemueller@kbsg.rwth-aachen.de](mailto:niemueller@kbsg.rwth-aachen.de)>

## Fawkes

Part of the Fawkes Robot Software Framework. Project website is at [http://www.fawkesrobotics.org](http://www.fawkesrobotics.org/)