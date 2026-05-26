---
title: passenger-stress-test(1) - Linux man page
source: "https://linux.die.net/man/1/passenger-stress-test"
---

# passenger-stress-test(1) - Linux man page

## Name

passenger-stress-test - stress tests a Phusion Passenger powered website.

## Synopsis

**passenger-stress-test** < *hostname* > < *app_roo* t> [ *options* ]

## Description

Stress test the given (Phusion Passenger-powered) website by

- crawling it with multiple concurrently running crawlers.

- gracefully restarting Apache at random times

- restarting the target (Phusion Passenger-powered) application at random times

## Options

**-c, --concurrency** < *number* >
: Number of crawlers to start (default = 20)

**-p, --apache-restart-interval** < *interval* >
: Gracefully restart Apache after < *interval* > minutes (default = 1440)

**-a, --app-restart-interval** < *interval* >
: Restart the application after < *interval* > minutes (default = 55)

**-h, --help**
: Output help information and exit.

## See Also

***[passenger-config](https://linux.die.net/man/1/passenger-config)** (1)* , ***[passenger-memory-stats](https://linux.die.net/man/8/passenger-memory-stats)** (8)* , ***[passenger-status](https://linux.die.net/man/8/passenger-status)** (8)*

User guide at [http://www.modrails.com/documentation.html](http://www.modrails.com/documentation.html)

## Author

Phusion Passenger is written by Phusion ([http://www.phusion.nl](http://www.phusion.nl/))

"Phusion" and "Phusion Passenger" are trademarks of Hongli Lai & Ninh Bui.

This manual page was written by Neil Wilson <[neil@brightbox.co.uk](mailto:neil@brightbox.co.uk)> for the Ubuntu project (but may be used by others).