---
title: cp_postgres_data_source(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/cp_postgres_data_source"
---

# cp_postgres_data_source(3) - Linux man page

## Name

cp_db_postgres, cp_postgres_data_source - cp_dbms postgres driver

## Synopsis

#include <cprops/db.h> #include <cprops/db_postgres.h>

**cp_data_source ***

: **cp_postgres_data_source(char *** *host* **,**

**int** *port* **, char *** *login* **, char *** *password* **, char *** *db_name* **, char *** *options* **, char *** *sslmode* **, char *** *krbsrvname* **, char *** *service* **);**

## Description

If configured --with-postgres, cprops provides a driver to access PostgresQL databases through the cp_dbms api. To use this api, create a data source with **postgres** as the driver name.

In addition to the basic connection parameters, the postgres driver recognizes the following parameters if inserted as keys on the *prm* table parameter to **[cp_dbms_get_data_source_prm](https://linux.die.net/man/3/cp_dbms_get_data_source_prm)** (3):

```
options    --  Command-line options to be sent to the server.
sslmode    --  determines whether or with what priority an SSL connection will
               be negotiated with the server.
krbsrvname --  Kerberos service name to use when authenticating with Kerberos 5.
service    --  Service name to use for additional parameters.
```
For more on these options, see the postgres libpq documentation.

If cprops was configured to link cp_dbms drivers statically, the postgres driver need not be loaded dynamically and **cp_postgres_data_source** may be called directly to obtain connections.

## See Also

**[cp_dbms_get_data_source](https://linux.die.net/man/3/cp_dbms_get_data_source)** (3), **[cp_dbms_get_data_source_prm](https://linux.die.net/man/3/cp_dbms_get_data_source_prm)** (3)

## Referenced By

**[cp_dbms](https://linux.die.net/man/3/cp_dbms)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDE6WK_9C1a5TrTVjnDlA2s&pixel=true) ![https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/temu-avi/image-crop/845638fd-5cb3-4676-a118-450e5421f1b6.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/845638fd-5cb3-4676-a118-450e5421f1b6.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS_YeMnxS7xed2t0MIGKOCJ7VLV9YEDTuAYeRAYrJpHbN_ec5V7YR7AL6oor765KlTrMpdlU6ayW1z9WHngmm8wjPzhQg)