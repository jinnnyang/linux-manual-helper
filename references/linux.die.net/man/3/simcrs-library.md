---
title: simcrs-library(3) - Linux man page
source: "https://linux.die.net/man/3/simcrs-library"
---

# simcrs-library(3) - Linux man page

## Name

simcrs-library - C++ Simulated Travel-Oriented Distribution System Library

## Synopsis

```
#include <simcrs/...>
```

## Description

SimCRS aims at providing a clean API and a simple implementation, as a C++ library, of a Travel-oriented Distribution System. It corresponds to the simulated version of the real-world Computerized Reservation Systems (CRS).

SimCRS makes an extensive use of existing open-source libraries for increased functionality, speed and accuracy. In particular the Boost (C++ Standard Extensions: [http://www.boost.org](http://www.boost.org/)) library is used.

The library covers the following areas:

• Schedule (flight-periods) parsing and management: travel solution finding

• Inventory (flight-dates) parsing and management: availability calculation and sell management

• Pricing

• Distributed airline inventories

• Codeshare and alliances

## See Also

****[simcrs](https://linux.die.net/man/1/simcrs)** (1)** , **[simcrs-config](https://linux.die.net/man/1/simcrs-config)** (1)

## Support

Please report any bugs to [https://sourceforge.net/apps/trac/simcrs/report](https://sourceforge.net/apps/trac/simcrs/report)

## Copyright

Copyright © 2009-2011 Denis Arnaud

See the COPYING file for more information on the (LGPLv2+) license, or directly on Internet:  
[http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html](http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html)