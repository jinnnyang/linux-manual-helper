---
title: wallflower(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/wallflower"
---

# wallflower(1) - Linux man page

## Name

wallflower - Sorry I can't dance, I'm hanging on to my friend's purse

## Synopsis

```
wallflower [options]
```

## Options

```
--application <name>       Name of the Dancer application
--destination <path>       Destination directory for the files

--include     <path>       Library paths to include
--environment <name>       Application environment (default: production)
--index       <filename>   Default name for index file (default: index.html)
--log         <level>      Dancer log level (default: warning)
--vhost       <vhost>      Default vhost, enforce vhost dir creation

--help                     Print a short online help and exit
--manual                   Print the full manual page and exit
```

## Description

**wallflower** turns your Dancer application into a static web site.

While not suitable for all applications, there are a number of use cases where this makes sense. Most web sites are in essence static. Without a way for user to update information on the site (via forms, comments, etc) the only changes in the web site come from sources that you control (including the database) and that are accessible in your development environment.

Using Dancer for a static web site actually makes a lot of sense, just because if gives you access to all the features of the framework for that site. Think of it as *extreme caching* .

So, forms could be processed on your development server (e.g. to update a local database), and the pages to be *published* would be a subset of all the URL that the application supports.

Turning such an application into a real static site (a set of pages to upload to a static web server) is just a matter of generating all possible URL for the static site and saving them to files.

**wallflower** does exactly that. It reads a list of URL , strips them from their query strings, turn them into "GET" requests and saves the body response to a file whose name matches the request pathinfo.

**wallflower** is not a generic offline browsing tool.

## Example

The web site created by "dancer -a mywebapp" is the perfect example. The complete list of URL needed to view the site is:

```
/
/css
/css/error.css
/css/style.css
/favicon.ico
/images/perldancer-bg.jpg
/images/perldancer.jpg
/javascripts/jquery.js
```

Passing this list to **wallflower** gives the following result:

```
$ wallflower -a mywebapp -d /tmp/output urls.txt
200 / => /tmp/output/index.html [5257]
200 /css/error.css => /tmp/output/css/error.css [1210]
200 /css/style.css => /tmp/output/css/style.css [2972]
200 /favicon.ico => /tmp/output/favicon.ico [1406]
200 /images/perldancer-bg.jpg => /tmp/output/images/perldancer-bg.jpg [7125]
200 /images/perldancer.jpg => /tmp/output/images/perldancer.jpg [2240]
200 /javascripts/jquery.js => /tmp/output/javascripts/jquery.js [72174]
```

Note that URL with a path ending with a "/" or a name without an extension will be considered to be a directory, and have the default "index" filename appended.

Any URL resulting in a status different than 200 will be logged, but not saved:

```
404 /css
500 foo/bar
```

## Author

Philippe Bruhat (BooK)

## License

This program is free software and is published under the same terms as Perl itself.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESECBc9m2oWI6tfD8bEpVvogw&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRr7gUytkw3aMSfbpkLCITMIyG2yhZ0Qo5_-PJcWJCorOxSRnpzsyXNcp9NU6OPfo8Jk24pcuCsa4Qqnp-IXqLgaMNAbw)