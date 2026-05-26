---
title: redshift(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/redshift"
---

# redshift(1) - Linux man page

## Name

redshift - Set color temperature of display according to time of day.

## Synopsis

**redshift** *-l LAT:LON -t DAY:NIGHT* [ *OPTIONS* ...]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEB3vNg8pvkoxis-73MNqQuc&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRULUMzkt6AMXj1UZ4q4rrTDnMastzMllqz8DCHQgZlKUXRujxHKum65DvSMBCYEMv9seMlY9-sT4EQC970JZQYzfIAvQ)

**redshift** adjusts the color temperature of your screen according to your surroundings. This may help your eyes hurt less if you are working in front of the screen at night.

The color temperature is set according to the position of the sun. A different color temperature is set during night and daytime. During twilight and early morning, the color temperature transitions smoothly from night to daytime temperature to allow your eyes to slowly adapt.

## Options

**-h**

Display this help message

**-v**

Verbose output
**-c** FILE
: Load settings from specified configuration file

**-g** R:G:B
: Additional gamma correction to apply

**-l** LAT:LON
: Your current location

**-l** PROVIDER
: Select provider for automatic location updates (Type 'list' to see available providers)

**-m** METHOD
: Method to use to set color temperature (Type 'list' to see available methods)

**-o**

One shot mode (do not continously adjust color temperature)

**-x**

Reset mode (remove adjustment from screen)

**-r**

Disable temperature transitions
**-t** DAY:NIGHT
: Color temperature to set at daytime/night

The neutral temperature is 6500K. Using this value will not change the color temperature of the display. Setting the color temperature to a value higher than this results in more blue light, and setting a lower value will result in more red light.

Default values:
: Daytime temperature: 5500K Night temperature: 3700K

## Example

Example for Copenhagen, Denmark:

: $ redshift -l 55.7:12.6 -t 5700:3600 -g 0.8 -m vidmode -v

## Author

**redshift** was written by Jon Lund Steffensen <[jonlst@gmail.com](mailto:jonlst@gmail.com)>.

Both **redshift** and this manual page are released under the GNU General Public License, version 3.

## Bugs

Please report bugs to <[https://bugs.launchpad.net/redshift](https://bugs.launchpad.net/redshift)>

## Known Issues

Redshift won't affect the color of your cursor when your graphics driver is configured to use hardware cursors. Some graphics drivers have an option to disable hardware cursors in xorg.conf.