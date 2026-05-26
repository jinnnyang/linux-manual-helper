---
title: shield-trigger-ufw(8) - Linux man page
source: "https://linux.die.net/man/8/shield-trigger-ufw"
---

# shield-trigger-ufw(8) - Linux man page

## Name

shield-trigger-ufw - program used with pam_shield PAM module to manage ip blocking

## Synopsis

**shield-trigger-ufw [add|del] <IP number>**

## Description

This is a program that manages the ip blocks for pam_shield PAM module via the "uncomplicated firewall" ***ufw** (8)* . shield-trigger-ufw is normally called by the pam_shield PAM module.

## Author

Jonathan Niehof <[jtniehof@gmail.com](mailto:jtniehof@gmail.com)>

## Project Location

[https://github.com/jtniehof/pam_shield](https://github.com/jtniehof/pam_shield)