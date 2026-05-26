---
title: "gst-typefind-0.8(1): print MIME type of file - Linux man page"
source: "https://linux.die.net/man/1/gst-typefind-0.8"
---

# gst-typefind-0.8(1) - Linux man page

## Name

gst-typefind - print MIME type of file

## Synopsis

**gst-typefind <file>**

## Description

*gst-typefind* uses the GStreamer type finding system to determine the relevant GStreamer plugin to parse or decode **file** , and the corresponding MIME type.

## Options

*gst-typefind* accepts the following options:

**--help**

Print help synopsis and available FLAGS
**--gst-info-mask=FLAGS**
: *GStreamer* info flags to set (list with --help)

**--gst-debug-mask=FLAGS**
: *GStreamer* debugging flags to set (list with --help)

**--gst-mask=FLAGS**
: *GStreamer* info and debugging flags to set (list with --help)

**--gst-plugin-spew**
: *GStreamer* info flags to set Enable printout of errors while loading *GStreamer* plugins

**--gst-plugin-path=PATH**
: Add directories separated with ':' to the plugin search path

## See Also

**gst-register** (1), **gst-launch** (1)

## Author

The GStreamer team at [http://gstreamer.net/](http://gstreamer.net/)