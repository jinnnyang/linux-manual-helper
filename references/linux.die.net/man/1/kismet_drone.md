---
title: kismet_drone(1) - Linux man page
source: "https://linux.die.net/man/1/kismet_drone"
---

# kismet_drone(1) - Linux man page

## Name

**kismet_drone** - Wireless sniffing and monitoring remote drone

## Synopsis

```
kismet_drone  [ -svh ] [ -f   config-file ] [ -c   capture-source ]
[ -C   enable-capture-sources ] [ -p   port ] [ -a   allowed-hosts ]
[ -N   server-name ]
```

## Description

**kismet_drone** supports all the capture sources available to Kismet. Instead of processing packets locally, kismet_drone makes them available via TCP to a remote kismet_server using the 'drone' capture source.

## Usage

**kismet_drone** should be configured as you would **kismet_server** . All logging, packet dissection, etc will take place on the remote kismet server using the 'drone' capture source.

**kismet_monitor** should be used to place capture sources into rfmonitor mode as needed, and **kismet_hopper** should be used for channel hopping.

**kismet_drone** is controlled by the **kismet_drone.conf** config file.

## Encryption

It may be desireable to encrypt the packet stream between the remote drone and the kismet system. Standard SSH packet tunneling or any other tunneling/forwarding system may be used, and is recommended.

## See Also

**[kismet](https://linux.die.net/man/1/kismet)** (1), **[kismet_drone.conf](https://linux.die.net/man/5/kismet_drone.conf)** (5)

## Author

Mike Kershaw

## Referenced By

**[kismet.conf](https://linux.die.net/man/5/kismet.conf)** (5), **[kismet_ui.conf](https://linux.die.net/man/5/kismet_ui.conf)** (5)