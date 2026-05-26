---
title: "lxc-destroy(1): destroy container - Linux man page"
source: "https://linux.die.net/man/1/lxc-destroy"
---

# lxc-destroy(1) - Linux man page

## Name

lxc-destroy - destroy a container.

## Synopsis

**lxc-destroy** *-n name* **[-f]** .SH "DESCRIPTION"

**lxc-destroy** destroys the system object previously created by the **lxc-create** command.

## Options

**-f**

If a container is running, stop it first. If this option is not specified and the container is running, then **lxc-destroy** will be aborted.

## Diagnostic

**The container was not found**

: The specified container for destruction was not found. It is probable it does not exists and was already destroyed.You can use the **lxc-ls -l** command to list the available containers on the system.

## See Also

**lxc** (1), **[lxc-create](https://linux.die.net/man/1/lxc-create)** (1), **lxc-destroy** (1), **[lxc-start](https://linux.die.net/man/1/lxc-start)** (1), **[lxc-stop](https://linux.die.net/man/1/lxc-stop)** (1), **[lxc-execute](https://linux.die.net/man/1/lxc-execute)** (1), **[lxc-kill](https://linux.die.net/man/1/lxc-kill)** (1), **[lxc-console](https://linux.die.net/man/1/lxc-console)** (1), **[lxc-monitor](https://linux.die.net/man/1/lxc-monitor)** (1), **[lxc-wait](https://linux.die.net/man/1/lxc-wait)** (1), **[lxc-cgroup](https://linux.die.net/man/1/lxc-cgroup)** (1), **[lxc-ls](https://linux.die.net/man/1/lxc-ls)** (1), **[lxc-ps](https://linux.die.net/man/1/lxc-ps)** (1), **lxc-info** (1), **[lxc-freeze](https://linux.die.net/man/1/lxc-freeze)** (1), **[lxc-unfreeze](https://linux.die.net/man/1/lxc-unfreeze)** (1), **[lxc-attach](https://linux.die.net/man/1/lxc-attach)** (1), **[lxc.conf](https://linux.die.net/man/5/lxc.conf)** (5)

## Author

Daniel Lezcano <[daniel.lezcano@free.fr](mailto:daniel.lezcano@free.fr)>

## Referenced By

**[lxc](https://linux.die.net/man/7/lxc)** (7), **[lxc-checkpoint](https://linux.die.net/man/1/lxc-checkpoint)** (1), **[lxc-restart](https://linux.die.net/man/1/lxc-restart)** (1)