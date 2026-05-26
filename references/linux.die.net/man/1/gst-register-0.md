---
title: "gst-register-0.8(1): register GStreamer plugins - Linux man page"
source: "https://linux.die.net/man/1/gst-register-0.8"
---

# gst-register-0.8(1) - Linux man page

## Name

gst-register - register GStreamer plugins

## Synopsis

**gst-register [OPTION...]**

## Description

*gst-register* is a tool that is used to register all the *GStreamer* plugins on your system. It creates a listing of their properties such that on startup of *GStreamer* based application do not need to load plugins until they need them.

## Options

*gst-register* accepts the following options:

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

**gst-inspect** (1), **gst-launch** (1), **gst-compprep** (1)

## Author

The GStreamer team at [http://gstreamer.net/](http://gstreamer.net/)