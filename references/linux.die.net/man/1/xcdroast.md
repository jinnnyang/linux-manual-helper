---
title: xcdroast(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/xcdroast"
---

# xcdroast(1) - Linux man page

## Name

xcdroast - graphical frontend to create or copy CDs.

## Synopsis

**xcdroast** [-d *<debug-level>* ] [-c *<config-directory>* ] [-l *<lib-directory>* ] [-o] [-n] [-w] [-a] [-f *"<list of scsi-devices>"* ] [--display *<display>* ] [--no-xshm]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELZgjnkKRLobm_tERenrLe8&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTqeulEO8Cfc5zhbDF95IyU3xLX31Pq-aHiYSsOOl5Eej24D5ff1nZJUskWZYtldMr-xWSPOUrfpol8pelPosqsqc51qw) **xcdroast** is a program-package dedicated to easy CD creation. It combines command line tools like *cdrecord* , *cdda2wav* , *readcd* and mkisofs into a graphical user interface.

With a few simple mouse-clicks you can copy or create your own CDs, without long study of any command line parameters.

### Options

**-d *<debug-level>***
: Run X-CD-Roast in debug mode, which causes a lot of text to be output on the console. Set the *debug-level* to 10 and reproduce the problem to generate a useable bug-report.

**-c *<config-directory>***
: Sets the directory where X-CD-Roast should look for the config files. By default this is set to $HOME/.xcdroast.

**-l *<lib-directory>***
: Sets the directory where X-CD-Roast should look for its library files (like icons, translations and sounds). By default this is /usr/lib/xcdroast-0.98 or /usr/local/lib/xcdroast-0.98 (depends on your installation).

**-o**
: 
  This disables multibyte font support. This might be handy when you have problems to display some special characters in the on-screen texts. (e.g. german umlauts)
  
  Note: This option has no effect on GTK2 builds.

**-n**
: Disables the cdrtools version check and allows X-CD-Roast to start when even wrong versions of cdrecord, mkisofs, readcd or cdda2wav are installed. Use at own risk! This also overrides the forced exit when you don't meet the 800x600 minimal resolution requirement.

**-w**
: Don't use cdrecord-ProDVD, even when it is installed. Sometimes it may be desireable to use only the free version of cdrecord. In this case you can disable ProDVD support here without needing to deinstall the ProDVD-binary.

**-a**
: 
  Disable additional scans for CD-Writers or CD-Readers. In addition to the usual SCSI transport support (generic scsi), X-CD-Roast also supports the experimental ATA-transport of the latest linux kernels. If you set this option then this extra support will be disabled.
  
  On Mac OS X this option will disable the display of the autodiskmount daemon handling code. Useful when you have other means to handle the mount issue.

**-f *"<list of scsi-devices>"***
: Will not scan for devices, but force X-CD-Roast to use the given ones (semicolon seperated list). Most useful on AIX or OpenBSD system where scanning fails. Can be also used to use remote-SCSI devices. You can set these devices also within the setup menu.

**--display *<display>***
: Use the designated X display.

**--no-xshm**
: Do not use the X Shared Memory extension. If X-CD-Roast is being displayed on a remote X server, this probably needs to be enabled. Also useful for any X server that doesn't properly support the X shared memory extension. This will result in slower performance than with X shared memory enabled.

## Multiple concurrent instances

It is possible to start X-CD-Roast more than once at the same time. This way you can write to several CD-Writers if your system can handle the load.

Be sure to give each instance of X-CD-Roast own devices and don't scan for devices while another copy of X-CD-Roast is already running. Also note that writing two CDs at the same time requires that the writers are at a own IDE bus each. (Real SCSI devices should be fine.)

## Bugs

This 'man' page is to short. Really useable information can be found in the documentation included with X-CD-Roast, in the FAQ on [http://www.xcdroast.org/faq](http://www.xcdroast.org/faq) or the online tutorial on [http://www.xcdroast.org/manual](http://www.xcdroast.org/manual)

## Author

Thomas Niederreiter *<[tn@xcdroast.org](mailto:tn@xcdroast.org)>*

Homepage of X-CD-Roast: [http://www.xcdroast.org](http://www.xcdroast.org/)

## See Also

***[cdrecord](https://linux.die.net/man/1/cdrecord)** (1)* , ***[cdda2wav](https://linux.die.net/man/1/cdda2wav)** (1)* , ***[readcd](https://linux.die.net/man/1/readcd)** (1)* , ***[mkisofs](https://linux.die.net/man/8/mkisofs)** (8)* .