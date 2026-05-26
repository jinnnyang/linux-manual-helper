---
title: virt-sanlock-cleanup(8) - Linux man page
source: "https://linux.die.net/man/8/virt-sanlock-cleanup"
---

# virt-sanlock-cleanup(8) - Linux man page

## Name

```
virt-sanlock-cleanup - remove stale sanlock resource lease files
```

## Synopsis

```
virt-sanlock-cleanup
```

## Description

This tool removes any resource lease files created by the sanlock lock manager plugin. The resource lease files only need to exist on disks when a guest using the resource is active. This script reclaims the disk space used by resources which are not currently active.

## Exit Status

Upon successful processing of leases cleanup, an exit status of 0 will be set. Upon fatal error a non-zero status will be set.

## Author

Daniel Berrange

## Bugs

Report any bugs discovered to the libvirt community via the mailing list "[http://libvirt.org/contact.html](http://libvirt.org/contact.html)" or bug tracker "[http://libvirt.org/bugs.html](http://libvirt.org/bugs.html)". Alternatively report bugs to your software distributor / vendor.

## Copyright

Copyright © 2011 Red Hat, Inc.

## License

virt-sanlock-cleanup is distributed under the terms of the GNU GPL v2+. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE

## See Also

**[virsh](https://linux.die.net/man/1/virsh)** (1), online instructions "[http://libvirt.org/locking.html](http://libvirt.org/locking.html)"