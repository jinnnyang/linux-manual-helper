---
title: guestfs-ruby(3) - Linux man page
source: "https://linux.die.net/man/3/guestfs-ruby"
---

# guestfs-ruby(3) - Linux man page

## Name

guestfs-ruby - How to use libguestfs from Ruby

## Synopsis

```
require 'guestfs'
g = Guestfs::Guestfs.new()
g.add_drive_opts("disk.img",
                 :readonly => 1, :format => "raw")
g.launch()
```

## Description

This manual page documents how to call libguestfs from the Ruby programming language. This page just documents the differences from the C API and gives some examples. If you are not familiar with using libguestfs, you also need to read **[guestfs](https://linux.die.net/man/3/guestfs)** (3).

**EXCEPTIONS**

Errors from libguestfs functions are mapped into the "Error" exception. This has a single parameter which is the error message (a string).

## EXAMPLE 1: CREATE A DISK IMAGE

```
# Example showing how to create a disk image.

require 'guestfs'

output = "disk.img"

g = Guestfs::Guestfs.new()

# Create a raw-format sparse disk image, 512 MB in size.
File.open(output, "w") {
  |f| f.truncate(512 * 1024 * 1024)
}

# Set the trace flag so that we can see each libguestfs call.
 g.set_trace (1)

# Attach the disk image to libguestfs.
g.add_drive_opts(output, :format => "raw")

# Run the libguestfs back-end.
g.launch();

# Get the list of devices.  Because we only added one drive
# above, we expect that this list should contain a single
# element.
devices = g.list_devices()
if devices.length != 1 then
  raise "error: expected a single device from list-devices"
end

# Partition the disk as one single MBR partition.
g.part_disk(devices[0], "mbr")

# Get the list of partitions.  We expect a single element, which
# is the partition we have just created.
partitions = g.list_partitions()
if partitions.length != 1 then
  raise "error: expected a single partition from list-partitions"
end

# Create a filesystem on the partition.
g.mkfs("ext4", partitions[0])

# Now mount the filesystem so that we can add files.
g.mount_options("", partitions[0], "/")

# Create some files and directories.
g.touch("/empty")
message = "Hello, world\n"
g.write("/hello", message)
g.mkdir("/foo")

# This one uploads the local file /etc/resolv.conf into
# the disk image.
g.upload("/etc/resolv.conf", "/foo/resolv.conf")

# Because we wrote to the disk and we want to detect write
# errors, call g.shutdown.  You don't need to do this:
# g.close will do it implicitly.
g.shutdown()

# Note also that handles are automatically closed if they are
# reaped by the garbage collector.  You only need to call close
# if you want to close the handle right away.
g.close()
```

## EXAMPLE 2: INSPECT A VIRTUAL MACHINE DISK IMAGE

```
# Example showing how to inspect a virtual machine disk.

require 'guestfs'

if ARGV.length == 0
  puts "usage: inspect_vm disk.img"
  exit 1
end
disk = ARGV[0]

g = Guestfs::Guestfs.new()

# Attach the disk image read-only to libguestfs.
g.add_drive_opts(disk, :readonly => 1)

# Run the libguestfs back-end.
g.launch()

# Ask libguestfs to inspect for operating systems.
roots = g.inspect_os()
if roots.length == 0
  puts "inspect_vm: no operating systems found"
  exit 1
end

for root in roots do
  printf("Root device: %s\n", root)

  # Print basic information about the operating system.
  printf("  Product name: %s\n", g.inspect_get_product_name(root))
  printf("  Version:      %d.%d\n",
         g.inspect_get_major_version(root),
         g.inspect_get_minor_version(root))
  printf("  Type:         %s\n", g.inspect_get_type(root))
  printf("  Distro:       %s\n", g.inspect_get_distro(root))

  # Mount up the disks, like guestfish -i.
  #
  # Sort keys by length, shortest first, so that we end up
  # mounting the filesystems in the correct order.
  mps = g.inspect_get_mountpoints(root)
  mps = mps.sort {|a,b| a[0].length <=> b[0].length}
  for mp in mps do
    begin
      g.mount_ro(mp[1], mp[0])
    rescue Guestfs::Error => msg
      printf("%s (ignored)\n", msg)
    end
  end

  # If /etc/issue.net file exists, print up to 3 lines.
  filename = "/etc/issue.net"
  if g.is_file filename then
    printf("--- %s ---\n", filename)
    lines = g.head_n(3, filename)
    for line in lines do
      puts line
    end
  end

  # Unmount everything.
  g.umount_all()
end
```

## See Also

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVFlkaZ_XUWBsuM7GWoMGmwQwMzb7Vxd9tvTqQ_Z_BmsJ85mKkyWxsbnrHKkFRbw0aJN5H-nr_grHp0tVzE4Pn2m0EZcea9MlvcVDUG3T1xcqnMR8pMPUXPGBQzNzewsKlkh3RBe6bqENehwFAYv2utLE9ID995-o-9qcxZRVxkKWEcFjwz8o6D4yrOCsn0C7FJhpYXVSAIJ5ugTNDqQxzZOTMTrFBqHhE3EIuZFSib_7CGooddv7Gb0_bahxi0LWk06tjAHQ8VPKGaCrW3Il-AwWtN-R1w6-2bxk_1NYoVc_eue05BzfPZgEnQ1cQuMlVRiIoJDyRlZbXeWUidULBw4TvwBrJayQkWR38ivaEoYPDS3C4ZK_SK6lGr4ZAgwaJFr4vBRVssvYhpvUX6x7XIj3UIBQZI1Xhzr7jhQ8S2FMvt-oMo0RLDfBPNV6OCt2YiWmh7dz3Ag3xbIhtFyoBti22VC8H146MI8rQqHfMkc1BhibZ_tId9atw652eTsttmYuNbO_lDnGKAY6PvfIqyUtRhrR-adBAbKtsGaqMzYOoeyXaRT84J-VCyRrOQF8fIL4_baEGWHIx20tBrFoVi5eP7lPF2PqGdarbWr14l9xrz1_38oPjrQTdV5VPJgZnDUFNklyzcTIRS_AEPJFTBFKulzqOsbecThPhy-sr06vwzmRcn1atq1srDjP3lkuwQqsRal0nWxJSNJvabIkYsCIJhQbKPKQbMm0bO2hpl0sdzP7wgn1VNL0ckD4tO0C2Vf4KMMgJRIVesAVlUqWtfv3uWeqR_b9YKzrI6QQwu3mDUpoC9lxirPJ7y6_cqcMvUs-xoqEzPESBqx-ERanVvjEdtfzIyMq8Iu8EqMxFadHcqciwCPPeqLcAuJoC7ckXzB5b-x6iXRP8pfcFpatK8ccrDpmhd2QLf-WirHpQAhLCPKhyZqsniOoIolTg53igqfBbYOBbSvwV_xNdkYenM7qV8maz4YCXm_0MI8DiKrNlVlpi8M-1sHAnHzQ6ELRViR3KSrSjScSzJIPJ3zk4luMGuaMIWQXaokhNsl6s9DjSjGmKTJZCk3FXAfdYSDJ5lqpPek0n7fE21JjoN-Y93hoelWV8u-L0Xmx1ALSdNAr00_7VLW6Vxuwu9zS7lhjjKZxj_3oFzntlgqqnqE5l1tTCfxO3fte_sPzP35NfHee9qLwXJIfsWyAVZ3fIMrQjtnP3yJlnS5mn36-9gvNp3s40BKEYxKcAL5PRHrWQ5Kx1vKPShFFu79rnDVaT-oRgOlVR2qUqQwuV3BBNVoYCJPyR4_XZGSbVrmlcLzp3XUkGx3xkM-K6tBFokBQiF6RCUAGi-es1A4kGdvLND-mULwb6cjEdRp79DTYXepvhew43gXuwBkoB5l8rXbh_TsVeTHsvdj6BFp1FVqnPRnWb5-aVxZAmoti6HZAQU4udSRfEP6wW6PhiMb2GN-D_58Eq9jR2dB4mSX2CXTXgZeOgeo8qYZ7LCJIbsC7f9Qila31eXaI4wgX3MOMkM9R86nOJgE4wi8J0hg5wVqJcOkZb0FmSEVPJGPQQCVfHzGFLL5voJKGoYkBvEoQqyHNC721dQ4xeUYl8xqgyH6UnZ50eUX1r7IN8dOkSFTnwfAGM6AGR1y_1s-NYKDqdokSQ6B8hmNpkNe6JJwCvRD5NbjcdxKmYgcYqXSJjIYICAxe67J3b5ZFhf1jfq6NIowolQoSiacskWbRG4mV-jRZs5108qnS3Kc2Y_1YBjYxzqpnpN7D2lQWax7qvJQWNZ6A1sU7AD5gGO8j4-oD6aJkv9HkQJqEPdP5Rf5GzkazCRBnZl4lpz7tSY5iXPLqxvY1mrZC621WdrxGuPZl_LKVcqnWChPUGvOPVxiSGwwJlfSqIDGRiYh8xgemthYauD_4zgUrG8n6uybwcg1n49kveUbxqpVdoWsadOol3IRdJZ1eH_hlV2lrdumQMHP8Gzf__QioRs0tApd9aX6AA0j_XHqWHRMNyHx1OJBWv7-vfedUH7ATFxkLrFy4edREJjKFZGljpAc1wHm2L978D6q8KKwrc-j8uaTym8bxVgacZXnt5mpXrZAv3peFTfpMqG9ns_G_6orog8ky0Cti_Wv8dFb4rFqCmRX6EG3lbGjDW6JeqWaQErMvb55JubmOv-Cgodd38PNQzbwyvtdJTJlt9KkuZQxdSMJxp2--Yx1n1E1b2zjmW_gLzJCmNwo44tnkZIu0l6VxIxnt-zcvtACItLdF2mZZ-7VR1rLaYcj1dBxcCywQYETCdC4BnFpzptpP2IXEWVird3qPMIy8NQ6vD60muMjsCx4NCA6o0cYrD_i3yLanPgkANSfzTkVwSMhTcd0dL09yhMQDcVEdBJjZ-ScF1LDqPa7BX2qleqjr8waB3fTbtVQjL-M8UZKU2h84EFXhAmMib3PmJ0PhoAVJwiqFqNQAp9pJmKE_IYJQ9M31DiTiLGh_En-H5FqzUG_H9ryT-HSxxtv6YXekSnQGptY7dJQqg41tETeCRkje__pyi2aGigzO25G0mj9BPcVw__JqxxwzQzU0zjAolZBdoxng&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTexBnjrKn6uNIV5G0C-7r0dMqzXtyknDDLsf2R-HbQCDZY0VmwtzLbZU1nFgEWLTvTqOlNXpgozoG28MdPzNU1gZbjiQ)

**[guestfs](https://linux.die.net/man/3/guestfs)** (3), **[guestfs-examples](https://linux.die.net/man/3/guestfs-examples)** (3), **guestfs-erlang** (3), **[guestfs-java](https://linux.die.net/man/3/guestfs-java)** (3), **[guestfs-ocaml](https://linux.die.net/man/3/guestfs-ocaml)** (3), **[guestfs-perl](https://linux.die.net/man/3/guestfs-perl)** (3), **[guestfs-python](https://linux.die.net/man/3/guestfs-python)** (3), **[guestfs-recipes](https://linux.die.net/man/1/guestfs-recipes)** (1), [http://libguestfs.org/](http://libguestfs.org/).

## Authors

Richard W.M. Jones ("rjones at redhat dot com")

## Copyright

Copyright © 2010-2012 Red Hat Inc.

## License

This manual page contains examples which we hope you will use in your programs. The examples may be freely copied, modified and distributed for any purpose without any restrictions.

## Bugs

To get a list of bugs against libguestfs, use this link: [https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&product=Virtualization+Tools](https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&product=Virtualization+Tools)

To report a new bug against libguestfs, use this link: [https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&product=Virtualization+Tools](https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&product=Virtualization+Tools)

When reporting a bug, please supply:

• The version of libguestfs.

• Where you got libguestfs (eg. which Linux distro, compiled from source, etc)

• Describe the bug accurately and give a way to reproduce it.

• Run **[libguestfs-test-tool](https://linux.die.net/man/1/libguestfs-test-tool)** (1) and paste the **complete, unedited** output into the bug report.