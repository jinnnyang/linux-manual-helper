---
title: "gpodder(1): Media aggregator/Podcast catcher - Linux man page"
source: "https://linux.die.net/man/1/gpodder"
---

# gpodder(1) - Linux man page

## Name

gpodder - A Media aggregator and Podcast catcher

## Synopsis

**gpodder** [ *options* ]

## Description

gPodder enables you to subscribe to RSS feeds and download podcast episodes from these feeds.

Downloaded podcasts can either be synchronized to portable MP3 players (including iPods) or played back on the user's desktop.

The Maemo 4 and Maemo 5 environments will be automatically detected, and a suitable UI will be used. You can override this behaviour with the **--maemo** and **--fremantle** switches.

See ***[gpo](https://linux.die.net/man/1/gpo)** (1)* for the command-line interface.

## Options

**--version**
: show program's version number and exit

**-h** , **--help**
: show this help message and exit

**-v** , **--verbose**
: Print debugging output to stdout

**-m** , **--maemo**
: Force using the Maemo 4 user interface

**-f** , **--fremantle**
: Force using the Maemo 5 user interface

**-s** URL, **--subscribe** = *URL*
: Subscribe to the given URL