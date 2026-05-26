---
title: "spoon(3): Spiffy Application Building Framework - Linux man page"
source: "https://linux.die.net/man/3/spoon"
---

# spoon(3) - Linux man page

## Name

Spoon - A Spiffy Application Building Framework

## Synopsis

```
Out of the Cutlery Drawer
And onto the Dinner Table
```

## Description

Spoon is an Application Framework that is designed primarily for building Social Software web applications. The Kwiki wiki software is built on top of Spoon.

Spoon::Base is the primary base class for all the Spoon::* modules. Spoon.pm inherits from Spiffy.pm.

Spoon is not an application in and of itself. (As compared to Kwiki) You need to build your own applications from it.

## See Also

Kwiki, Spork, Spiffy, IO::All

## Dedication

This project is dedicated to the memory of Iain "Spoon" Truskett.

## Credit

Dave Rolsky and Chris Dent have made major contributions to this code base. Of particular note, Dave removed the memory cycles from the hub architecture, allowing safe use with mod_perl.

(Dave, Chris and myself currently work at Socialtext, where this framework is heavily used.)

## Author

Ingy dA~Xt Net <[ingy@cpan.org](mailto:ingy@cpan.org)>

## Copyright

Copyright © 2004. Brian Ingerson. All rights reserved. Copyright © 2006. Ingy dA~Xt Net. All rights reserved.

This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.

See [http://www.perl.com/perl/misc/Artistic.html](http://www.perl.com/perl/misc/Artistic.html)