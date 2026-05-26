---
title: cherokee-worker(1) - Linux man page
source: "https://linux.die.net/man/1/cherokee-worker"
---

# cherokee-worker(1) - Linux man page

## Name

cherokee-worker - Cherokee Web Server internal worker

## Synopsis

**cherokee-worker [options]**

## Description

**cherokee-worker** is a part of Cherokee, an extremely fast, flexible and embeddable web server. This executable is meant to be invoked only by ***[cherokee](https://linux.die.net/man/1/cherokee)** (1)* . Executing it directly is a discouraged practice.

## Development

This binary implements the Cherokee Web Server functionality, although it misses a few security features implemented on the main executable: ***[cherokee](https://linux.die.net/man/1/cherokee)** (1)* .

Executing it alone could be only useful for debugging purposes.

## Author

Alvaro Lopez Ortega <[alvaro@alobbs.com](mailto:alvaro@alobbs.com)>. Manual page maintained by Taher Shihadeh <[taher@unixwars.com](mailto:taher@unixwars.com)>