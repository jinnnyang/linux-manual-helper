---
title: "fvcmpp(1): FireVision colormap post-processor - Linux man page"
source: "https://linux.die.net/man/1/fvcmpp"
---

# fvcmpp(1) - Linux man page

## Name

fvcmpp - FireVision colormap post-processor

## Synopsis

```
fvcmpp  -i  infile  -o  outfile
```

## Description

This program applies some useful postprocessing steps to colormaps to make them more reliable. It basically computes a weighted sum to fill holes in the colormap.

Input and output files are FireVision colormap files.

## Options

**-i** *infile*

: Input file.

**-o** *outfile*
: Output file.

## Examples

**fvcmpp -i input.colormap -o output.colormap**

: Postprocess the colormap from input.colormap and write the result to the file output.colormap.

## See Also

**[fawkes](https://linux.die.net/man/8/fawkes)** (8)

## Author

Written by Daniel Beck <[beck@kbsg.rwth-aachen.de](mailto:beck@kbsg.rwth-aachen.de)>

## Documentation

Documentation by Tim Niemueller <[niemueller@kbsg.rwth-aachen.de](mailto:niemueller@kbsg.rwth-aachen.de)>

## Fawkes

Part of the Fawkes Robot Software Framework. Project website is at [http://www.fawkesrobotics.org](http://www.fawkesrobotics.org/)