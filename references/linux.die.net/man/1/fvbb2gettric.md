---
title: fvbb2gettric(1) - Linux man page
source: "https://linux.die.net/man/1/fvbb2gettric"
---

# fvbb2gettric(1) - Linux man page

## Name

fvbb2gettric - Get configuration file from Bumblebee 2 camera

## Synopsis

```
fvbb2gettric   file
```

## Description

Open the first available Bumblebee 2 camera on the IEEE1394 bus and read the Triclops context and write it to *file* for later offline usage. This is useful when post-processing images offline at a later time.

## Examples

**fvbb2gettric context.dat**

: Read context from camera and write to context.dat.

## See Also

**[fawkes](https://linux.die.net/man/8/fawkes)** (8)

## Author

Written by Tim Niemueller <[niemueller@kbsg.rwth-aachen.de](mailto:niemueller@kbsg.rwth-aachen.de)>

## Documentation

Documentation by Tim Niemueller <[niemueller@kbsg.rwth-aachen.de](mailto:niemueller@kbsg.rwth-aachen.de)>

## Fawkes

Part of the Fawkes Robot Software Framework. Project website is at [http://www.fawkesrobotics.org](http://www.fawkesrobotics.org/)