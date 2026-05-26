---
title: "roundup-server(1): start roundup web server - Linux man page"
source: "https://linux.die.net/man/1/roundup-server"
---

# roundup-server(1) - Linux man page

## Name

roundup-server - start roundup web server

## Synopsis

**roundup-server** [ *options* ] [ **name=** *tracker home* ]*

## Options

**-C** *file*
: Use options read from the configuration file (see below).

**-n** *hostname*
: Sets the host name.

**-p** *port*
: Sets the port to listen on.

**-d** *file*
: Daemonize, and write the server's PID to the nominated file.

**-l** *file*
: Sets a filename to log to (instead of stdout). This is required if the -d option is used.

**-i** *file*
: Sets a filename to use as a template for generating the tracker index page. The variable "trackers" is available to the template and is a dict of all configured trackers.

**-s**
: Enables to use of SSL.

**-e** *file*
: Sets a filename containing the PEM file to use for SSL. If left blank, a temporary self-signed certificate will be used.

**-h**
: print help

**name=** *tracker home*
: Sets the tracker **home** (s) to use. The **name** variable is how the tracker is identified in the URL (it's the first part of the URL path). The *tracker home* variable is the directory that was identified when you did "roundup-admin init". You may specify any number of these name=home pairs on the command-line. For convenience, you may edit the TRACKER_HOMES variable in the roundup-server file instead. Make sure the name part doesn't include any url-unsafe characters like spaces, as these confuse the cookie handling in browsers like IE.

## Examples

**roundup-server -p 9000 bugs=/var/tracker reqs=/home/roundup/group1**
: Start the server on port **9000** serving two trackers; one under **/bugs** and one under **/reqs** .

## Configuration File

See the "admin_guide" in the Roundup "doc" directory.

## Author

This manpage was written by Bastian Kleineidam <[calvin@debian.org](mailto:calvin@debian.org)> for the Debian distribution of roundup.

The main author of roundup is Richard Jones <[richard@users.sourceforge.net](mailto:richard@users.sourceforge.net)>.