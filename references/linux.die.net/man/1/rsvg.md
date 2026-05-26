---
title: "rsvg(1): Turn SVG files into raster images - Linux man page"
source: "https://linux.die.net/man/1/rsvg"
---

# rsvg(1) - Linux man page

## Name

rsvg - Turn SVG files into raster images.

## Synopsis

**rsvg** [options] in.svg out.png

## Description

RSVG coverts SVG images into PNG, JPEG, and ICO raster images.

### Options

*-d --dpi-x number*
: Set the X resolution of the image in pixels per inch. RSVG's current default is 90dpi

*-p --dpi-y number*
: Set the Y resolution of the image in pixels per inch. RSVG's current default is 90dpi

*-x --x-zoom number*
: X Zoom factor, as a percentage. If unspecified, 1.0 is used as the default.

*-y --y-zoom number*
: Y Zoom factor, as a percentage. If unspecified, 1.0 is used as the default.

*-w --width integer*
: Specify how wide you wish the image to be. If unspecified, the natural width of the image is used as the default.

*-h --height integer*
: Specify how tall you wish the image to be. If unspecified, the natural height of the image is used as the default.

*-f --format [png, jpeg, ico]*
: Specify the output format you wish the image to be saved in. If unspecified, PNG is used as the default.

*-q --quality integer*
: Specify JPEG compression factor. Number must be between 1 and 100, inclusive.

*-v --version*
: Display what version of rsvg this is.

## More Information

[http://librsvg.sourceforge.net/](http://librsvg.sourceforge.net/) [http://www.w3.org/TR/SVG11/](http://www.w3.org/TR/SVG11/) [http://www.gnome.org/](http://www.gnome.org/)

## Authors

Dom Lachowicz ([cinamod@hotmail.com](mailto:cinamod@hotmail.com)), Caleb Moore ([c.moore@student.unsw.edu.au](mailto:c.moore@student.unsw.edu.au)), and a host of others.

## Referenced By

**[inkscape](https://linux.die.net/man/1/inkscape)** (1)