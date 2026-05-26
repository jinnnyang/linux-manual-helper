---
title: "checkquorum(8): Check Quorum Watchdog Script - Linux man page"
source: "https://linux.die.net/man/8/checkquorum"
---

# checkquorum(8) - Linux man page

## Name

checkquorum - Check Quorum Watchdog Script

## Synopsis

**checkquorum**

## **Description**

The **checkquorum** watchdog script, when copied to the */etc/watchdog.d* directory and after enabling/starting the watchdog daemon causes the node to reboot if quorum is lost and not regained within a user configurable amount of time (default: 60 seconds).

## Options

The checkquorum script includes several options which can be set by editing the script with a text editor.

**$wait_time**
: Amount of time in seconds to wait after quorum is lost before trigger a reboot (Default: 60 seconds).

**$hardreboot**
: Instantly reboot the machine without cleanly shutting down the system. Useful when the machine may hang on reboot. Set to 1 to hard reboot the system, 0 to do a normal reboot.

## Notes

**checkquorum** should never be called outside of watchdog except for debugging purposes.

## See Also

***[watchdog](https://linux.die.net/man/8/watchdog)** (8)*