---
title: unpack200-java-1.6.0-openjdk(1) - Linux man page
source: "https://linux.die.net/man/1/unpack200-java-1.6.0-openjdk"
---

# unpack200-java-1.6.0-openjdk(1) - Linux man page

## Name

unpack200 - JAR Unpacking tool

## Synopsis

***unpack200*** *[ options* ] *input-file JAR-file*

Options may be in any order. The last option on the command line supersedes all previously specified options.

input-file
: Name of the input file, which can be a pack200 gzip file or a pack200 file. The input could also be JAR file produced by **pack200** (1) with an effort of 0. In this case the contents of the input file will be copied to the output JAR file with the Pack200 marker.

JAR-file
: Name of the output JAR file.

## Description

*unpack200* is a native implementation that transforms a packed file produced by **pack200** (1) into a JAR file. Typical usage:

*% unpack200 myarchive.pack.gz myarchive.jar*
In this example, the *myarchive.jar* is produced from *myarchive.pack.gz* using the default *unpack200* settings.

## Options

**Standard Options**

***-Hvalue --deflate-hint=*** *value*
Sets the deflation to be *true* , *false* , or *keep* on all entries within a JAR file. The default mode is *keep* . If *true* or *false* , overrides the default behavior and sets the deflation mode on all entries within the output JAR file.

**Non-Standard Options**

***-r --remove-pack-file***
Removes the input packed file.
***-v --verbose***
Outputs minimal messages. Multiple specification of this option will output more verbose messages.
***-q --quiet***
Specifies quiet operation with no messages.
***-lfilename --log-file=*** *filename*
Specifies a log file to output messages.

## Exit Status

The following exit values are returned:

*0* if successful completion;

*>0* if an error occurred.

## See Also

: 
  *
  
  pack200 - JAR Packing Tool
  
  *
  
  ***pack200** (1)* , ***jar** (1)* , ***jarsigner** (1)* , ***attributes** (5)* man pages
  
  *
  
  Java SE Documentation
  
  *
  
  *Java Deployment Guide - Pack200* @
: [http://java.sun.com/javase/6/docs/technotes/guides/deployment/deployment-guide/pack200.html](http://java.sun.com/javase/6/docs/technotes/guides/deployment/deployment-guide/pack200.html)
: 
  *
  
  *jar* - Java Archive Tool
  
  *
  
  *jarsigner* - JAR Signer tool @
: [http://java.sun.com/javase/6/docs/technotes/tools/solaris/jarsigner.html](http://java.sun.com/javase/6/docs/technotes/tools/solaris/jarsigner.html)

## Notes

This command should not be confused with ***unpack** (1)* . They are distinctly separate products.

The Java SE API Specification provided with the SDK is the superseding authority, in case of discrepancies.