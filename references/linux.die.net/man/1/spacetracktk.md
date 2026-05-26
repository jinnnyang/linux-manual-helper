---
title: spacetracktk(1) - Linux man page
source: "https://linux.die.net/man/1/spacetracktk"
---

# spacetracktk(1) - Linux man page

## Name

SpaceTrackTk - Perl/Tk application to fetch satellite orbit data.

## Synopsis

This application provides a windowed interface to the Astro::SpaceTrack module, based on the Perl/Tk windowing system. All you do is issue the command

```
$ SpaceTrackTk
```

You will be presented with a splash screen, followed by a login window. In order to get full functionality, you must have a Space Track account. It is the username and password of this account that you enter into the login screen.

You have the option to skip the login. This gives you reduced functionality, since you are limited to the data provided by redistributers known to Astro::SpaceTrack. The reduced functionality is apparent in two ways:

* The Space Track sources do not appear in the "Object ID source" drop list.

* The "Include common names" checkbox does not appear on the retrieval window, since you get whatever the redistributer provides.

## Environment

If SPACETRACK_OPT sets direct to 1, the login screen is skipped, and the functionality is as though you skipped the login (i.e. reduced). Otherwise, if a username and password are available from either SPACETRACK_USER or SPACETRACK_OPT , you are logged in automatically and the login screen is skipped.

Please see Astro::SpaceTrack for the details.

## Modifications

```
(no version) T. R. Wyant
  initial release.
0.013 24-Nov-2005 T. R. Wyant
  Added version.
  Added support for direct-fetching of data.
  Added ability to skip login.
  Added POD.
0.014 22-Feb-2006 T. R. Wyant
  Support iridium_status.
0.015 30-May-2006 T. R. Wyant
  Support spaceflight and amsat.
0.016 13-Jul-2006 T. R. Wyant
  Support search_date().
0.017 25-Jul-2006 T. R. Wyant
  Support spaceflight -all, shuttle, iss.
  Don't display data window when query fails.
0.018 - 08-Sep-2006 T. R. Wyant
  Add settings window and help window.
```

## Acknowledgments

The author wishes to thank Dr. T. S. Kelso of <[http://celestrak.com/](http://celestrak.com/)> and the staff of <[http://www.space-track.org/](http://www.space-track.org/)> (whose names are unfortunately unknown to me) for their co-operation, assistance and encouragement in the development of the Astro::SpaceTrack module.

## Author

Thomas R. Wyant, III ( *wyant at cpan dot org* )

## Copyright

Copyright 2005, 2006, 2007, 2008, 2009 by Thomas R. Wyant, III ( *wyant at cpan dot org* ). All rights reserved.

This script is free software; you can use it, redistribute it and/or modify it under the same terms as Perl itself.

The data obtained by this script is subject to the Space Track user agreement (<[http://www.space-track.org/perl/user_agreement.pl](http://www.space-track.org/perl/user_agreement.pl)>).

This software is provided without any warranty of any kind, express or implied. The author will not be liable for any damages of any sort relating in any way to this software.