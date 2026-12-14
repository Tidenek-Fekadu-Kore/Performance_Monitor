--Query1:Get alldata_node_timestamputc                                             values 
--pgAdmin ,Total rows: 
SELECT data_node_timestamputc                                                              
FROM public.relational_json_table_montoldre;
--Query1.1:Get all data_cnssrfdatatypename values 
--pgAdmin ,Total rows:  
SELECT data_cnssrfdatatypename
FROM public.relational_json_table_montoldre;
--Query1.2:Get all applicationName values 
--pgAdmin ,Total rows: 
SELECT applicationname
FROM public.relational_json_table_montoldre;
--Query1.3:Get all data_cnssrfconfigmm3hash32 values 
--pgAdmin ,Total rows: 
SELECT data_cnssrfconfigmm3hash32
FROM public.relational_json_table_montoldre;
--Query1.4:Get all deveui values from montoldre 
--pgAdmin ,Total rows: 
SELECT  deveui
FROM public.relational_json_table_montoldre;
--Query1.5:Get all servertimestampUTC values 
--pgAdmin ,Total rows: 
SELECT  servertimestamputc
FROM public.relational_json_table_montoldre;
--Query1.6:Retrieve all rows where servertimestampUTC is not null 
--pgAdmin ,Total rows: 
SELECT  servertimestamputc
FROM public.relational_json_table_montoldre
WHERE  servertimestamputc IS NOT NULL;
--Query1.7:Retrieve all rows where timestampUTC is not null 
--pgAdmin ,Total rows: 
SELECT data_node_timestamputc                                            
FROM public.relational_json_table_montoldre
WHERE data_node_timestamputc IS NOT NULL;  
--Query1.8:Retrieve all rows where data_cnssrfdatatypename is not null 
--pgAdmin ,Total rows: 2235654
SELECT  data_cnssrfdatatypename
FROM public.relational_json_table_montoldre
WHERE  data_cnssrfdatatypename IS NOT NULL;
--Query1.9:Retrieve all rows where applicationname is not null 
--pgAdmin ,Total rows: 
SELECT  applicationname
FROM public.relational_json_table_montoldre
WHERE  applicationname IS NOT NULL;
--Query1.10:Retrieve all rows where data_cnssrfconfigmm3hash32 is not null 
--pgAdmin ,Total rows: 
SELECT  data_cnssrfconfigmm3hash32
FROM public.relational_json_table_montoldre
WHERE  data_cnssrfconfigmm3hash32 IS NOT NULL;
--Query1.11:Retrieve all rows where deveui is not null 
--pgAdmin ,Total rows: 
SELECT  deveui
FROM public.relational_json_table_montoldre
WHERE  deveui IS NOT NULL;

-- Query2:  with SELECT * public.relational_json_table_montoldre
--pgAdmin ,Total rows: 
SELECT *
FROM public.relational_json_table_montoldre;
-- Query2.1: Retrieve all rows where data_cnssrfconfigmm3hash32 is not null
--pgAdmin ,Total rows: 
SELECT *
FROM public.relational_json_table_montoldre
WHERE  data_cnssrfconfigmm3hash32 IS NOT NULL;
-- Query2.2: Retrieve all rows where data_node_timestamputc is not null -HWINF0                                          
--pgAdmin ,Total rows: 
SELECT *
FROM public.relational_json_table_montoldre
WHERE data_node_timestamputc IS NOT NULL;
-- Query2.3: Retrieve all rows where data_cnssrfdatatypename is not null
--pgAdmin ,Total rows: 
SELECT *
FROM public.relational_json_table_montoldre
WHERE  data_cnssrfdatatypename IS NOT NULL;
-- Query2.4: Retrieve all rows where applicationname is not null
--pgAdmin ,Total rows: 
SELECT *
FROM public.relational_json_table_montoldre
WHERE  applicationname IS NOT NULL;
-- Query2.5:Retrieve all rows where deveui is not null 
--pgAdmin ,Total rows:
SELECT *
FROM public.relational_json_table_montoldre
WHERE deveui IS NOT NULL;
--Query2.6:Retrieve all rows where servertimestampUTC is not null 
--pgAdmin ,Total rows: 
SELECT *
FROM public.relational_json_table_montoldre
WHERE servertimestamputc IS NOT NULL;

-- Query3: Get distinct application names
--pgAdmin ,Total rows: 
SELECT DISTINCT applicationname 
FROM public.relational_json_table_montoldre;
-- Query3.1: Get distinct data_cnssrfconfigmm3hash32
--pgAdmin ,Total rows: 
SELECT DISTINCT data_cnssrfconfigmm3hash32
FROM public.relational_json_table_montoldre;
-- Query3.2: Get distinct data-node-timestampUTC
--pgAdmin ,Total rows: 
SELECT DISTINCT data_node_timestamputc                                             
FROM public.relational_json_table_montoldre;
-- Query3.3: Get distinct servertimestampUTC
--pgAdmin ,Total rows: 
SELECT DISTINCT servertimestamputc
FROM public.relational_json_table_montoldre
-- Query3.4: Get distinct data-CNSSRFDataTypeName 
--pgAdmin ,Total rows: 
SELECT DISTINCT data_cnssrfdatatypename
FROM public.relational_json_table_montoldre;
-- Query3.5: Get distinct deveui
--pgAdmin ,Total rows: 
SELECT DISTINCT deveui
FROM public.relational_json_table_montoldre;

-- Query4: Retrieve all distinct rows from montoldre_row
--pgAdmin ,
SELECT DISTINCT *
FROM public.relational_json_table_montoldre;
-- Query4.1: Retrieve all rows where applicationName is not null-HWINFO
--pgAdmin ,Total rows: 2235825
SELECT DISTINCT *
FROM public.relational_json_table_montoldre
WHERE applicationname IS NOT NULL;
-- Query4.2: Retrieve all distinct rows where deveui is not null
--pgAdmin ,Total rows: 2235825
SELECT DISTINCT *
FROM public.relational_json_table_montoldre
WHERE deveui IS NOT NULL;
-- Query4.3: Retrieve all rows where data-CNSSRFConfigMM3Hash32 is not null
--pgAdmin ,Total rows: 2225872
SELECT DISTINCT *
FROM public.relational_json_table_montoldre
WHERE data_cnssrfconfigmm3hash32 IS NOT NULL;
-- Query4.4: Retrieve all distinct rows where data-CNSSRFDataTypeName is not null
--pgAdmin ,Total rows: 2235654
SELECT DISTINCT *
FROM public.relational_json_table_montoldre
WHERE data_cnssrfdatatypename IS NOT NULL;
-- Query4.5: Retrieve all distinct rows where data-node-timestampUTC is not null
--pgAdmin ,Total rows: 2225771
SELECT DISTINCT *
FROM public.relational_json_table_montoldre
WHERE data_node_timestamputc  IS NOT NULL;
-- Query4.6: Retrieve all distinct rows where servertimestamputc is not null
--pgAdmin ,Total rows: 2225771
SELECT DISTINCT *
FROM public.relational_json_table_montoldre
WHERE servertimestamputc  IS NOT NULL;


-- Query5: Retrieve all rows where data-node-timestampUTC 
--pgAdmin ,
SELECT data_node_timestamputc  AS Timestamp
FROM public.relational_json_table_montoldre
GROUP BY Timestamp;
-- Query5.1: Retrieve all rows of data_cnssrfconfigmm3hash32
--pgAdmin ,
SELECT data_cnssrfconfigmm3hash32 AS CNSSRFConfigMM3Hash32
FROM public.relational_json_table_montoldre
GROUP BY CNSSRFConfigMM3Hash32;
-- Query5.2: Retrieve all  rows of servertimestampUTC 
--pgAdmin ,
SELECT  servertimestamputc AS date
FROM public.relational_json_table_montoldre
GROUP BY date;
-- Query5.3: Retrieve all rows of measureName 
--pgAdmin ,
SELECT data_cnssrfdatatypename AS measureName
FROM public.relational_json_table_montoldre
GROUP BY measureName;
-- Query5.4: Retrieve all rows of applicationName
--pgAdmin ,
SELECT applicationname AS applicationName
FROM public.relational_json_table_montoldre
GROUP BY applicationName;
-- Query5.5: Retrieve all rows of DeviceIdentifier
--pgAdmin ,
SELECT deveui AS DeviceIdentifier
FROM public.relational_json_table_montoldre
GROUP BY DeviceIdentifier;

-- Query6: Retrieve all rows of data-node-timestampUTC 
--pgAdmin ,Total rows: 119166
SELECT  data_node_timestamputc                                             AS Timestamp 
FROM public.relational_json_table_montoldre
GROUP BY Timestamp;
-- Query6.1: Retrieve all rows of data_cnssrfconfigmm3hash32 
--pgAdmin ,Total rows: 50
SELECT  data_cnssrfconfigmm3hash32 AS CNSSRFConfigMM3Hash32
FROM public.relational_json_table_montoldre
GROUP BY CNSSRFConfigMM3Hash32;
-- Query6.2: Retrieve all distinct rows of servertimestampUTC 
--pgAdmin ,Total rows: 122098
SELECT  servertimestampUTC AS date
FROM public.relational_json_table_montoldre
GROUP BY date;
-- Query6.3: Retrieve all distinct rows of data-CNSSRFDataTypeName 
--pgAdmin ,Total rows: 19
SELECT  data_cnssrfdatatypename AS CNSSRFDataTypeName
FROM public.relational_json_table_montoldre
GROUP BY CNSSRFDataTypeName;
-- Query6.4: Retrieve all distinct rows of applicationName 
--pgAdmin ,Total rows: 1
SELECT  applicationname AS applicationName
FROM public.relational_json_table_montoldre
GROUP BY applicationName;
-- Query6.5: Retrieve all distinct rows of deveui 
--pgAdmin ,Total rows: 10
SELECT  deveui AS DeviceIdentifier
FROM public.relational_json_table_montoldre
GROUP BY DeviceIdentifier;


-- Query7: Calculate the average of data-temperature  
--pgAdmin ,
SELECT 
       AVG(( data_temperature)::float) AS AverageTemperature,
       COUNT( deveui )AS DeviceIdentifierCOUNT
FROM public.relational_json_table_montoldre;
-- Query7.1: Calculate the average data-node-batteryVoltage 
--pgAdmin ,
SELECT    
       AVG(( data_node_batteryvoltage)::float) AS AverageBatteryVoltage,
       COUNT( deveui )AS DeviceIdentifierCOUNT
FROM public.relational_json_table_montoldre;
-- Query7.2: Calculate the average applicationid  
--pgAdmin ,
SELECT 
       AVG((applicationid)::float) AS Averageapplicationid,
       COUNT( deveui )AS DeviceIdentifierCOUNT
FROM 
    public.relational_json_table_montoldre;


-- Query8: Calculate the average of data-temperature 
SELECT  deveui AS DeviceIdentifier, 
       AVG((data_temperature)::float) AS AverageTemperature,
       COUNT( deveui )AS DeviceIdentifierCOUNT
FROM public.relational_json_table_montoldre
GROUP BY DeviceIdentifier;
-- Query8.1: Calculate the average data-node-batteryVoltage  
SELECT  deveui AS DeviceIdentifier,    
       AVG((data_node_batteryvoltage)::float) AS AverageBatteryVoltage,
       COUNT( deveui )AS DeviceIdentifierCOUNT
FROM public.relational_json_table_montoldre
GROUP BY DeviceIdentifier;
-- Query8.2: Calculate the average applicationid  
SELECT  deveui AS DeviceIdentifier, 
       AVG((applicationid)::float) AS Averageapplicationid,
       COUNT( deveui )AS DeviceIdentifierCOUNT
FROM public.relational_json_table_montoldre
GROUP BY DeviceIdentifier;


-- Query9: Calculate the SUM of data_temperature 
SELECT 
       SUM(( data_temperature)::float) AS sumTemperature,
       COUNT( deveui )AS DeviceIdentifierCOUNT
FROM public.relational_json_table_montoldre;
-- Query9.1: Calculate the SUM data-node-batteryVoltage 
SELECT    
       SUM(( data_node_batteryVoltage)::float) AS sumBatteryVoltage,
       COUNT( deveui )AS DeviceIdentifierCOUNT
FROM public.relational_json_table_montoldre;
-- Query9.2: Calculate the SUM applicationid  for each deveui 
SELECT  
       SUM((applicationid)::float) AS sumapplicationid,
       COUNT( deveui )AS DeviceIdentifierCOUNT
FROM public.relational_json_table_montoldre;


-- Query10: Calculate the SUM of data_temperature 
SELECT  deveui AS DeviceIdentifier,
       SUM(( data_temperature)::float) AS AverageTemperature,
       COUNT( deveui )AS DeviceIdentifierCOUNT
FROM public.relational_json_table_montoldre
GROUP BY DeviceIdentifier;
-- Query10.1: Calculate the SUM data-node-batteryVoltage 
SELECT  deveui AS DeviceIdentifier,    
       SUM(( data_node_batteryVoltage)::float) AS AverageBatteryVoltage,
       COUNT( deveui )AS DeviceIdentifierCOUNT
FROM public.relational_json_table_montoldre
GROUP BY DeviceIdentifier;
-- Query10.2: Calculate the SUM applicationid 
SELECT  deveui AS DeviceIdentifier,    
       SUM((applicationid)::float) AS Averageapplicationid,
       COUNT( deveui )AS DeviceIdentifierCOUNT
FROM public.relational_json_table_montoldre
GROUP BY DeviceIdentifier;


-- Query11: Calculate the MIN of data-temperature- -HWINFO
SELECT 
       MIN( data_temperature),
       COUNT( deveui )AS DeviceIdentifierCOUNT
FROM public.relational_json_table_montoldre;
-- Query11.1: Calculate the MIN data-node-batteryVoltage  for each deveui 
SELECT    
       MIN( data_node_batteryVoltage) ,
       COUNT( deveui )AS DeviceIdentifierCOUNT
FROM public.relational_json_table_montoldre;
-- Query11.2: Calculate the MIN applicationid  for each deveui 
SELECT 
       MIN(applicationid),
       COUNT( deveui )AS DeviceIdentifierCOUNT
FROM 
    public.relational_json_table_montoldre;



-- Query12: Calculate the MIN of data-temperature 
SELECT  deveui AS DeviceIdentifier,
       MIN(( data_temperature)::float) AS AverageTemperature,
       COUNT( deveui )AS DeviceIdentifierCOUNT
FROM public.relational_json_table_montoldre
GROUP BY DeviceIdentifier;
-- Query12.1: Calculate the MIN data-node-batteryVoltage 
SELECT  deveui AS DeviceIdentifier,    
       MIN((data_node_batteryVoltage)::float) AS AverageBatteryVoltage,
       COUNT( deveui )AS DeviceIdentifierCOUNT
FROM public.relational_json_table_montoldre
GROUP BY DeviceIdentifier;
-- Query12.2: Calculate the MIN applicationid 
SELECT  deveui AS DeviceIdentifier,    
       MIN(( applicationid)::float) AS Averageapplicationid,
       COUNT( deveui )AS DeviceIdentifierCOUNT
FROM public.relational_json_table_montoldre
GROUP BY DeviceIdentifier;


-- Query13: Calculate the MAX of data-temperature  
SELECT 
       MAX( data_temperature) AS maxTemperature
FROM public.relational_json_table_montoldre;
-- Query13.1: Calculate the MAX data-node-batteryVoltage 
SELECT    
       MAX (data_node_batteryVoltage) AS maxBatteryVoltage
FROM public.relational_json_table_montoldre;
-- Query13.2: Calculate the MAXapplicationid 
SELECT 
       MAX( applicationid) AS maxapplicationid
FROM 
    public.relational_json_table_montoldre;


-- Query14: Calculate the MAX of data-temperature 
SELECT  deveui AS DeviceIdentifier,
       MAX(( data_temperature)::float) AS maxTemperature,
       COUNT( deveui )AS DeviceIdentifierCOUNT
FROM public.relational_json_table_montoldre
GROUP BY DeviceIdentifier;
-- Query14.1: Calculate the MAX data-node-batteryVoltage 
SELECT  deveui AS DeviceIdentifier,    
       MAX((data_node_batteryVoltage)::float) AS maxBatteryVoltage,
       COUNT( deveui )AS DeviceIdentifierCOUNT
FROM public.relational_json_table_montoldre
GROUP BY DeviceIdentifier;
-- Query14.2: Calculate the MAX applicationid 
SELECT  deveui AS DeviceIdentifier,    
       MAX(( applicationid)::float) AS maxapplicationid,
       COUNT( deveui )AS DeviceIdentifierCOUNT
FROM public.relational_json_table_montoldre
GROUP BY DeviceIdentifier;


--Query15: CAST
SELECT  data_temperature
FROM 
    public.relational_json_table_montoldre
WHERE 
    CAST( data_temperature AS float) IS NOT NULL;
--Query15.1: CAST
SELECT  data_node_batteryVoltage
FROM 
    public.relational_json_table_montoldre
WHERE 
    CAST (data_node_batteryVoltage AS float) IS NOT NULL;

--Query15.2: CAST
SELECT  applicationid
FROM 
    public.relational_json_table_montoldre
WHERE 
    CAST( applicationid AS integer) IS NOT NULL;


--Query16: CAST with GROUPBY
SELECT data_temperature AS temperature
FROM 
    public.relational_json_table_montoldre
WHERE 
    CAST( data_temperature AS float) IS NOT NULL
GROUP BY temperature;
--Query16.1: CAST with GROUPBY
SELECT data_node_batteryVoltage AS batteryVoltage
FROM 
    public.relational_json_table_montoldre
WHERE 
    CAST( data_node_batteryVoltage AS float) IS NOT NULL
GROUP BY batteryVoltage;
--Query16.2: CAST with GROUPBY
SELECT applicationid AS applicationid
FROM 
    public.relational_json_table_montoldre
WHERE 
    CAST( applicationid AS float) IS NOT NULL
GROUP BY applicationid;


--Query17:Total rows: 2235825 ,Query complete 00:00:38.651
SELECT a.applicationid, a.deveui
FROM public.relational_json_table_montoldre a
JOIN public.relational_json_table_montoldre b ON a.applicationid = b.applicationid;

--Query17.1:Total rows: 2235825 ,Query complete 00:00:38.651
SELECT a.applicationid, a.deveui
FROM public.relational_json_table_montoldre a
JOIN public.relational_json_table_montoldre b
  ON a.applicationid = b.applicationid
LIMIT 1000;


--Query17.2 split  json_montoldre_row table in  two based on the applicationid and combine them by their deveui
--pgAdmin ,Total rows: 1000 ,Query complete 00:00:27.599
-- Step 1: Split the table into two parts
-- Step 1: Split the table into two parts
CREATE TEMP TABLE relational_json_table_montoldre_part1 AS
SELECT applicationid, deveui
FROM public.relational_json_table_montoldre
WHERE (applicationid::BIGINT) % 2 = 0;

CREATE TEMP TABLE relational_json_table_montoldre_part2 AS
SELECT applicationid, deveui
FROM public.relational_json_table_montoldre
WHERE (applicationid::BIGINT) % 2 = 1;

-- Step 2: Join on 'deveui'
SELECT p1.applicationid,
       p1.deveui,
       p2.applicationid AS matched_applicationid
FROM relational_json_table_montoldre_part1 p1
LEFT JOIN relational_json_table_montoldre_part2 p2
       ON p1.deveui = p2.deveui 
LIMIT 1000;


-- Query18:
SELECT  'data_temperature' AS Temperature,
    ((data_temperature)::float + 5) AS TemperaturePlusFive     
FROM public.relational_json_table_montoldre;
-- Query18.1:Addition-HWINFO
SELECT  data_node_batteryVoltage AS Temperature,
    ((data_node_batteryVoltage) ::float + 5) AS batteyVoltagePlusFive     
FROM public.relational_json_table_montoldre;
-- Query18.2:Addition
SELECT  applicationid AS Temperature,
    ((applicationid)::float + 5) AS applicationIdPlusFive     
FROM public.relational_json_table_montoldre;

-- Query19:
SELECT   data_temperature AS temperature,
    (( data_temperature)::float - 5) AS temperatureMinusFive     
FROM public.relational_json_table_montoldre;
-- Query19.1:
SELECT   data_node_batteryVoltage AS batteryVoltag,
    ((data_node_batteryVoltage)::float - 5) AS batteryVoltagMinusFive     
FROM public.relational_json_table_montoldre;
-- Query19.2:
SELECT   applicationid AS temperature,
    (( applicationid)::float - 5) AS applicationidminusFive     
FROM public.relational_json_table_montoldre;


-- Query20:
SELECT   data_temperature AS temperature,
    (( data_temperature)::float * 5) AS TemperatureMultiplyFive     
FROM public.relational_json_table_montoldre;
-- Query20.1:
SELECT   data_node_batteryVoltage AS Temperature,
    ((data_node_batteryVoltage)::float * 5) AS batteryVoltagMultiplyFive    
FROM public.relational_json_table_montoldre;
-- Query20.2:
SELECT   applicationid AS applicationid,
    (( applicationid)::float * 5) AS applicationidMultiplyFive     
FROM public.relational_json_table_montoldre;


-- Query21:
SELECT   data_temperature AS temperature,
    (( data_temperature)::float / 5) AS temperatureDivideFive     
FROM public.relational_json_table_montoldre;
-- Query21.1:
SELECT   data_node_batteryVoltage AS batteryVoltag,
    (( data_node_batteryVoltage)::float / 5) AS batteryVoltagDivideFive   
FROM public.relational_json_table_montoldre;
-- Query21.2:
SELECT   applicationid AS applicationid,
    (( applicationid)::float / 5) AS applicationidDiveFive     
FROM public.relational_json_table_montoldre;


