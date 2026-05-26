---
title: "rrdupdate(1): Store new set of values into RRD - Linux man pagetemu"
source: "https://linux.die.net/man/1/rrdupdate"
---

# rrdupdate(1) - Linux man page

## Name

rrdupdate - Store a new set of values into the RRD

## Synopsis

**rrdtool** { **update** | **updatev** } *filename* [ **--template** | **-t** *ds-name* [ **:** *ds-name* ]...] **N** | *timestamp* **:** *value* [ **:** *value* ...] *at-timestamp* **@** *value* [ **:** *value* ...] [ *timestamp* **:** *value* [ **:** *value* ...] ...]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKIDUdaiL-luzP3tPkoI5tw&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT-CNuFK9P7NUqhscyjqmGXKsAH6z4-0Avl9wcrjXWYALn74SobiOah2vUtTVyHZIazg73xq43qxiWDeuDHWLmi2IwQQg)

The **update** function feeds new data values into an **RRD** . The data is time aligned (interpolated) according to the properties of the **RRD** to which the data is written.

**updatev**

This alternate version of **update** takes the same arguments and performs the same function. The *v* stands for *verbose* , which describes the output returned. **updatev** returns a list of any and all consolidated data points (CDPs) written to disk as a result of the invocation of update. The values are indexed by timestamp (time_t), RRA (consolidation function and PDPs per CDP ), and data source (name). Note that depending on the arguments of the current and previous call to update, the list may have no entries or a large number of entries.
*filename*
: The name of the **RRD** you want to update.

**--template** | **-t** *ds-name* [ **:** *ds-name* ]...
: 
  By default, the **update** function expects its data input in the order the data sources are defined in the RRD , excluding any COMPUTE data sources (i.e. if the third data source **DST** is COMPUTE , the third input value will be mapped to the fourth data source in the **RRD** and so on). This is not very error resistant, as you might be sending the wrong data into an RRD .
  
  The template switch allows you to specify which data sources you are going to update and in which order. If the data sources specified in the template are not available in the RRD file, the update process will abort with an error message.
  
  While it appears possible with the template switch to update data sources asynchronously, **RRDtool** implicitly assigns non-COMPUTE data sources missing from the template the **UNKNOWN** value.
  
  Do not specify a value for a COMPUTE **DST** in the **update** function. If this is done accidentally (and this can only be done using the template switch), **RRDtool** will ignore the value specified for the COMPUTE **DST** .

**N** | *timestamp* **:** *value* [ **:** *value* ...]
: 
  The data used for updating the RRD was acquired at a certain time. This time can either be defined in seconds since 1970-01-01 or by using the letter 'N', in which case the update time is set to be the current time. Negative time values are subtracted from the current time. An AT_STYLE TIME SPECIFICATION (see the *rrdfetch* documentation) may also be used by delimiting the end of the time specification with the '@' character instead of a ':'. Getting the timing right to the second is especially important when you are working with data-sources of type **COUNTER** , **DERIVE** or **ABSOLUTE** .
  
  The remaining elements of the argument are DS updates. The order of this list is the same as the order the data sources were defined in the RRA . If there is no data for a certain data-source, the letter **U** (e.g., N:0.1:U:1) can be specified.
  
  The format of the value acquired from the data source is dependent on the data source type chosen. Normally it will be numeric, but the data acquisition modules may impose their very own parsing of this parameter as long as the colon ( **:** ) remains the data source value separator.

## Example

"rrdtool update demo1.rrd N:3.44:3.15:U:23"

Update the database file demo1.rrd with 3 known and one **UNKNOWN** value. Use the current time as the update time.

"rrdtool update demo2.rrd 887457267:U 887457521:22 887457903:2.7"

Update the database file demo2.rrd which expects data from a single data-source, three times. First with an **UNKNOWN** value then with two regular readings. The update interval seems to be around 300 seconds.

## Author

Tobias Oetiker <[tobi@oetiker.ch](mailto:tobi@oetiker.ch)>