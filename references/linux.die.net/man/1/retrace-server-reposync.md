---
title: retrace-server-reposync(1) - Linux man page
source: "https://linux.die.net/man/1/retrace-server-reposync"
---

# retrace-server-reposync(1) - Linux man page

## Name

retrace-server-reposync - Maintains local repository cache for Retrace server.

## Synopsis

*retrace-server-reposync* distribution version architecture

## Description

The tool downloads new packages from public repositories to a local repository cache. A proper plugin for every distribution needs to be installed in plugins directory (by default */usr/share/retrace-server/plugins* ). Should be set up in root's or retrace's crontab to run every day.

## Authors

• Michal Toman < *[mtoman@redhat.com](mailto:mtoman@redhat.com)* >