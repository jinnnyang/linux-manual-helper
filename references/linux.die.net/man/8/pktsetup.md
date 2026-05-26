---
title: pktsetup(8) - Linux man page
source: "https://linux.die.net/man/8/pktsetup"
---

# pktsetup(8) - Linux man page

## Name

pktsetup - set up and tear down packet device associations

## Synopsis

**pktsetup** *packet_device block_device* **  
pktsetup -d** *packet_device*

## Description

**Pktsetup** is used to associate packet devices with CD or DVD block devices, so that the packet device can then be mounted and potentially used as a read/write filesystem. This requires kernel support for the packet device, and the UDF filesystem.

See: [http://packet-cd.sourceforge.net/](http://packet-cd.sourceforge.net/)

## Exit Status

**Pktsetup** returns 0 on success, nonzero on failure.

## Options

**-d** *packet-device*

: Delete the association between the specified *packet-device* and its block device.

## Example

The following commands provide an example of using the packet device.

```
cdrwtool -d /dev/sr0 -q
 pktsetup /dev/pktcdvd0 /dev/sr0

mount -t udf /dev/pktcdvd0 /mnt
  ...
 umount /dev/pktcdvd0
 pktsetup -d /dev/pktcdvd0
```

## Files

```
/dev/pktcdvd0,/dev/pktcdvd1,...  CD/DVD packet devices (block major=97)
```

## Author

```
Jens Axboe <axboe@suse.de>
```

## Availability

**pktsetup** is part of the udftools package and is available from [http://linux-udf.sourceforge.net](http://linux-udf.sourceforge.net/).

## See Also

**[cdrwtool](https://linux.die.net/man/1/cdrwtool)** (1)