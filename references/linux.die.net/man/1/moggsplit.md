---
title: "moggsplit(1): split Ogg logical streams - Linux man page"
source: "https://linux.die.net/man/1/moggsplit"
---

# moggsplit(1) - Linux man page

## Name

moggsplit - split Ogg logical streams

## Synopsis

**moggsplit** *filename* ...

## Description

**moggsplit** splits a multiplexed Ogg stream into separate files. For example, it can separate an OGM into separate Ogg DivX and Ogg Vorbis streams, or a chained Ogg Vorbis file into two separate files.

## Options

--extension
: Use the supplied extension when generating new files; the default is **ogg** .

--pattern
: Use the supplied pattern when generating new files. This is a Python keyword format string with three variables, *base* for the original file's base name, *stream* for the stream's serial number, and *ext* for the extension give by **--extension** .  
  The default is **%(base)s-%(stream)d.%(ext)s** .

## Authors

Joe Wreschnig