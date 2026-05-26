---
title: lxc-ps(1) - Linux man page
source: "https://linux.die.net/man/1/lxc-ps"
---

# lxc-ps(1) - Linux man page

## Name

lxc-ps - list the processes belonging to a specific container.

## Synopsis

**lxc-ps [--name name] [--lxc] [ps option]** .SH "DESCRIPTION"

**lxc-ps** is a wrapper tp ps command to report the name of lxc container associated to reported processes.

The cgroup fs must be mounted before container creation, to be able to have **lxc-ps** to find the container associated to processes.

The additionnal specified ps options must not remove the default ps header and the pid information, to be able to have the **lxc-ps** to find the container associated to processes.

## Options

*--name NAME*

: specify the container *NAME* to limit the output to the processes belonging to this container name.

*--lxc*

limit the output to the processes belonging to all lxc containers.
**[ps options]**
: The **ps** options must be separated from **lxc-ps** options by the **--** parameter.

## Example

**lxc-ps --name foo -- --forest**

: list all the processes belonging to container 'foo' and show dependencies.

## See Also

**[ps](https://linux.die.net/man/1/ps)** (1),

## See Also

**lxc** (1), **[lxc-create](https://linux.die.net/man/1/lxc-create)** (1), **[lxc-destroy](https://linux.die.net/man/1/lxc-destroy)** (1), **[lxc-start](https://linux.die.net/man/1/lxc-start)** (1), **[lxc-stop](https://linux.die.net/man/1/lxc-stop)** (1), **[lxc-execute](https://linux.die.net/man/1/lxc-execute)** (1), **[lxc-kill](https://linux.die.net/man/1/lxc-kill)** (1), **[lxc-console](https://linux.die.net/man/1/lxc-console)** (1), **[lxc-monitor](https://linux.die.net/man/1/lxc-monitor)** (1), **[lxc-wait](https://linux.die.net/man/1/lxc-wait)** (1), **[lxc-cgroup](https://linux.die.net/man/1/lxc-cgroup)** (1), **[lxc-ls](https://linux.die.net/man/1/lxc-ls)** (1), **lxc-ps** (1), **lxc-info** (1), **[lxc-freeze](https://linux.die.net/man/1/lxc-freeze)** (1), **[lxc-unfreeze](https://linux.die.net/man/1/lxc-unfreeze)** (1), **[lxc-attach](https://linux.die.net/man/1/lxc-attach)** (1), **[lxc.conf](https://linux.die.net/man/5/lxc.conf)** (5)

## Author

Daniel Lezcano <[daniel.lezcano@free.fr](mailto:daniel.lezcano@free.fr)>

## Referenced By

**[lxc](https://linux.die.net/man/7/lxc)** (7), **[lxc-checkpoint](https://linux.die.net/man/1/lxc-checkpoint)** (1), **[lxc-restart](https://linux.die.net/man/1/lxc-restart)** (1)