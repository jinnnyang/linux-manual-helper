---
title: swift-container-sync(1) - Linux man page
source: "https://linux.die.net/man/1/swift-container-sync"
---

# swift-container-sync(1) - Linux man page

## Name

**swift-container-sync** - Openstack-swift container sync

## Synopsis

**swift-container-sync** [CONFIG] [-h|--help] [-v|--verbose] [-o|--once]

## Description

Swift has a feature where all the contents of a container can be mirrored to another container through background synchronization. Swift cluster operators configure their cluster to allow/accept sync requests to/from other clusters, and the user specifies where to sync their container to along with a secret synchronization key.

The swift-container-sync does the job of sending updates to the remote container. This is done by scanning the local devices for container databases and checking for x-container-sync-to and x-container-sync-key metadata values. If they exist, newer rows since the last sync will trigger PUTs or DELETEs to the other container.

## Documentation

More in depth documentation in regards to **swift-container-sync** and also about Openstack-Swift as a whole can be found at ***[http://swift.openstack.org/overview_container_sync.html](http://swift.openstack.org/overview_container_sync.html)*** and ***[http://docs.openstack.org](http://docs.openstack.org/)***

## See Also

*****[container-server.conf](https://linux.die.net/man/5/container-server.conf)** (5)***