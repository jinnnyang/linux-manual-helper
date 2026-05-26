---
title: "lrztar(1): Directory wrapper for lrzip - Linux man page"
source: "https://linux.die.net/man/1/lrztar"
---

# lrztar(1) - Linux man page

## Name

lrztar - Directory wrapper for lrzip

## Synopsis

```
lrztar [options] DIRECTORY
lrztar -d [options] DIRECTORY.tar.lrz
lrzuntar [options] DIRECTORY.tar.lrz
```

## Description

lrztar is a wrapper for compressing and decompressing whole directories with **[lrzip](https://linux.die.net/man/1/lrzip)** (1) to corresponding file "DIRECTORY.tar.lrz". lrzuntar is identical to "lrztar -d". lrztar takes the same options as lrzip.

## Options

See **[lrzip](https://linux.die.net/man/1/lrzip)** (1).

## Environment

None.

## Files

None.

## See Also

**[lrzip.conf](https://linux.die.net/man/5/lrzip.conf)** (5), **[lrzuntar](https://linux.die.net/man/1/lrzuntar)** (1), **[lrzip](https://linux.die.net/man/1/lrzip)** (1), **[lrunzip](https://linux.die.net/man/1/lrunzip)** (1), **[lrzcat](https://linux.die.net/man/1/lrzcat)** (1), **[bzip2](https://linux.die.net/man/1/bzip2)** (1), **[gzip](https://linux.die.net/man/1/gzip)** (1), **[lzop](https://linux.die.net/man/1/lzop)** (1), **[rzip](https://linux.die.net/man/1/rzip)** (1), **[zip](https://linux.die.net/man/1/zip)** (1)

## Authors

Program was written by Con Kolivas.

This manual page was written by Jari Aalto <[jari.aalto@cante.net](mailto:jari.aalto@cante.net)> (but may be used by others). Released under license GNU GPL version 2 or (at your option) any later version. For more information about license, visit <[http://www.gnu.org/copyleft/gpl.html](http://www.gnu.org/copyleft/gpl.html)>.