---
title: dc1394_grab_color_image(1) - Linux man page
source: "https://linux.die.net/man/1/dc1394_grab_color_image"
---

# dc1394_grab_color_image(1) - Linux man page

## Name

grab_color_image - grab an image using libdc1394

## Synopsis

**grab_color_image [ *--guid=/dev/video1394/x* ] [filename.ppm]**

## Description

Get one image using libdc1394 and store it as a portable pix map (ppm) image.

## Options

--guid
: specifies camera to use. default is the first camera found in the system. **--help** print help message

## Author

This manual page was written by Peter De Schrijver <[p2@debian.org](mailto:p2@debian.org)> for the Debian GNU/Linux system (but may be used by others) and added to upstream by Peter Antoniac <[theseinfeld@users.sf.net](mailto:theseinfeld@users.sf.net)>.