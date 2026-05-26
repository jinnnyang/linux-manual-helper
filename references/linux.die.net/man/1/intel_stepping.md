---
title: "intel_stepping(1): stepping info for Intel GPU - Linux man page"
source: "https://linux.die.net/man/1/intel_stepping"
---

# intel_stepping(1) - Linux man page

## Name

intel_stepping - Display the stepping information for an Intel GPU

## Synopsis

**intel_stepping**

## Description

**intel_stepping** is a tool to print the stepping information for an Intel GPU, along with the PCI ID and revision used to determine it. It requires root privilege to map the graphics device.

## Bugs

Not all the known stepping IDs or chipsets are included, so the output on some devices may not be as specific as possible.