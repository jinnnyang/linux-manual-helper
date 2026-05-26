---
title: swift-container-server(1) - Linux man page
source: "https://linux.die.net/man/1/swift-container-server"
---

# swift-container-server(1) - Linux man page

## Name

**swift-container-server** - Openstack-swift container server

## Synopsis

**swift-container-server** [CONFIG] [-h|--help] [-v|--verbose]

## Description

The Container Server's primary job is to handle listings of objects. It doesn't know where those objects are, just what objects are in a specific container. The listings are stored as sqlite database files, and replicated across the cluster similar to how objects are. Statistics are also tracked that include the total number of objects, and total storage usage for that container.

## Documentation

More in depth documentation in regards to **swift-container-server** and also about Openstack-Swift as a whole can be found at ***[http://swift.openstack.org/index.html](http://swift.openstack.org/index.html)*** and ***[http://docs.openstack.org](http://docs.openstack.org/)***

## See Also

*****[container-server.conf](https://linux.die.net/man/5/container-server.conf)** (5)***