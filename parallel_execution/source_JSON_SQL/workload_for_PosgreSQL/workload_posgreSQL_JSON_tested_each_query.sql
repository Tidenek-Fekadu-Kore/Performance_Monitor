--Query1:Get all 'data-node-timestampUTC' values from montoldre 
--pgAdmin ,Total rows: 2235825 ,Query complete 00:00:04.331
SELECT data ->> 'data-node-timestampUTC'
FROM connecsens.json_montoldre_row;
--Query1.1:Get all 'data-CNSSRFDataTypeName' values from montoldre 
--pgAdmin ,Total rows: 2235825 ,Query complete 00:00:04.270
SELECT data ->> 'data-CNSSRFDataTypeName'
FROM connecsens.json_montoldre_row;
--Query1.2:Get all 'applicationName' values from montoldre 
--pgAdmin ,Total rows: 2235825 ,Query complete 00:00:04.380
SELECT data ->> 'applicationName'
FROM connecsens.json_montoldre_row;
--Query1.3:Get all 'data-CNSSRFConfigMM3Hash32' values from montoldre 
--pgAdmin ,Total rows: 2235825 Query complete 00:00:04.439
SELECT data ->> 'data-CNSSRFConfigMM3Hash32'
FROM connecsens.json_montoldre_row;
--Query1.4:Get all 'devEUI' values from montoldre-HWINFO
--pgAdmin ,Total rows: 2235825 ,Query complete 00:00:04.317
SELECT data ->> 'devEUI'
FROM connecsens.json_montoldre_row;
--Query1.5:Get all 'servertimestampUTC' values from montoldre 
--pgAdmin ,Total rows: 2235825 ,Query complete 00:00:04.557
SELECT data ->> 'servertimestampUTC'
FROM connecsens.json_montoldre_row;

--Query1.6:Retrieve all rows where 'servertimestampUTC' is not null 
--pgAdmin ,Total rows: 2235825
SELECT data ->> 'servertimestampUTC'
FROM connecsens.json_montoldre_row
WHERE data ->> 'servertimestampUTC' IS NOT NULL;

--Query1.7:Retrieve all rows where 'timestampUTC' is not null 
--pgAdmin ,Total rows: 2225771
SELECT data ->> 'data-node-timestampUTC'
FROM connecsens.json_montoldre_row
WHERE data ->> 'data-node-timestampUTC' IS NOT NULL;

--Query1.8:Retrieve all rows where 'data-CNSSRFDataTypeName' is not null 
--pgAdmin ,Total rows: 2235654

SELECT data ->> 'data-CNSSRFDataTypeName'
FROM connecsens.json_montoldre_row
WHERE data ->> 'data-CNSSRFDataTypeName' IS NOT NULL;

--Query1.9:Retrieve all rows where 'applicationName' is not null 
--pgAdmin ,Total rows: 2235825
SELECT data ->> 'applicationName'
FROM connecsens.json_montoldre_row
WHERE data ->> 'applicationName' IS NOT NULL;

--Query1.10:Retrieve all rows where 'data-CNSSRFConfigMM3Hash32' is not null 
--pgAdmin ,Total rows: 2225872
SELECT data ->> 'data-CNSSRFConfigMM3Hash32'
FROM connecsens.json_montoldre_row
WHERE data ->> 'data-CNSSRFConfigMM3Hash32' IS NOT NULL;

--Query1.11:Retrieve all rows where 'devEUI' is not null 
--pgAdmin ,Total rows: 2235825
SELECT data ->> 'devEUI'
FROM connecsens.json_montoldre_row
WHERE data ->> 'devEUI' IS NOT NULL;



-- Query2:  with SELECT * connecsens.json_montoldre_row
--pgAdmin ,Total rows: 2235825 ,Query complete 00:00:59.020
SELECT *
FROM connecsens.json_montoldre_row;
-- Query2.1: Retrieve all rows where 'data-CNSSRFConfigMM3Hash32' is not null
--pgAdmin ,Total rows: 2225872 ,Query complete 00:01:03.601
SELECT *
FROM connecsens.json_montoldre_row
WHERE data ->> 'data-CNSSRFConfigMM3Hash32' IS NOT NULL;
-- Query2.2: Retrieve all rows where 'data-node-timestampUTC' is not null-HWINFO
--pgAdmin ,Total rows: 2225771 ,Query complete 00:00:54.569
SELECT *
FROM connecsens.json_montoldre_row
WHERE data ->> 'data-node-timestampUTC' IS NOT NULL;
-- Query2.3: Retrieve all rows where 'data-CNSSRFDataTypeName' is not null
--pgAdmin ,Total rows: 2235654 ,Query complete 00:01:00.420
SELECT *
FROM connecsens.json_montoldre_row
WHERE data ->> 'data-CNSSRFDataTypeName' IS NOT NULL;
-- Query2.4: Retrieve all rows where 'applicationName' is not null
--pgAdmin ,Total rows: 2235825 ,Query complete 00:00:58.009
SELECT *
FROM connecsens.json_montoldre_row
WHERE data ->> 'applicationName' IS NOT NULL;
-- Query2.5:Retrieve all rows where 'devEUI' is not null 
--pgAdmin ,Total rows: 2235825 ,Query complete 00:01:05.282
SELECT *
FROM connecsens.json_montoldre_row
WHERE data ->> 'devEUI' IS NOT NULL;

--Query2.6:Retrieve all rows where 'servertimestampUTC' is not null 
--pgAdmin ,Total rows: 2235825 ,Query complete 00:00:39.616
SELECT *
FROM connecsens.json_montoldre_row
WHERE data ->> 'servertimestampUTC' IS NOT NULL;

-- Query3: Get distinct 'application names'
--pgAdmin ,Total rows: 1 ,Query complete 00:00:03.655
SELECT DISTINCT data ->> 'applicationName' 
FROM connecsens.json_montoldre_row;
-- Query3.1: Get distinct 'data-CNSSRFConfigMM3Hash32'
--pgAdmin ,Total rows: 50 ,Query complete 00:00:03.912
SELECT DISTINCT data ->> 'data-CNSSRFConfigMM3Hash32' 
FROM connecsens.json_montoldre_row;
-- Query3.2: Get distinct 'data-node-timestampUTC'
--pgAdmin ,Total rows: 119166
SELECT DISTINCT data ->> 'data-node-timestampUTC' 
FROM connecsens.json_montoldre_row;
-- Query3.3: Get distinct 'servertimestampUTC'
--pgAdmin ,Total rows: 122098
SELECT DISTINCT data ->> 'servertimestampUTC' 
FROM connecsens.json_montoldre_row;
-- Query3.4: Get distinct 'data-CNSSRFDataTypeName' 
--pgAdmin ,Total rows: 19
SELECT DISTINCT data ->> 'data-CNSSRFDataTypeName' 
FROM connecsens.json_montoldre_row;
-- Query3.5: Get distinct 'devEUI'
--pgAdmin ,Total rows: 10
SELECT DISTINCT data ->> 'devEUI' 
FROM connecsens.json_montoldre_row;


-- Query4: Retrieve all distinct rows from json_montoldre_row
--pgAdmin ,
SELECT DISTINCT *
FROM connecsens.json_montoldre_row;
-- Query4.1: Retrieve all rows where 'applicationName' is not null
--pgAdmin ,Total rows: 2235825
SELECT DISTINCT *
FROM connecsens.json_montoldre_row
WHERE data ->> 'applicationName' IS NOT NULL;
-- Query4.2: Retrieve all distinct rows where 'devEUI' is not null
--pgAdmin ,Total rows: 2235825
SELECT DISTINCT *
FROM connecsens.json_montoldre_row
WHERE data ->> 'devEUI' IS NOT NULL;
-- Query4.3: Retrieve all rows where 'data-CNSSRFConfigMM3Hash32' is not null
--pgAdmin ,Total rows: 2225872
SELECT DISTINCT *
FROM connecsens.json_montoldre_row
WHERE data ->> 'data-CNSSRFConfigMM3Hash32' IS NOT NULL;
-- Query4.4: Retrieve all distinct rows where 'data-CNSSRFDataTypeName' is not null
--pgAdmin ,Total rows: 2235654
SELECT DISTINCT *
FROM connecsens.json_montoldre_row
WHERE data ->> 'data-CNSSRFDataTypeName' IS NOT NULL;
-- Query4.5: Retrieve all distinct rows where 'data-node-timestampUTC' is not null
--pgAdmin ,Total rows: 2225771
SELECT DISTINCT *
FROM connecsens.json_montoldre_row
WHERE data ->> 'data-node-timestampUTC' IS NOT NULL;


-- Query5: Retrieve all rows where 'data-node-timestampUTC' from  connecsens.json_montoldre_row-HWINFO
--pgAdmin ,
SELECT data ->> 'data-node-timestampUTC' AS Timestamp
FROM connecsens.json_montoldre_row
GROUP BY Timestamp;
-- Query5.1: Retrieve all rows of  data-CNSSRFConfigMM3Hash32' from connecsens.json_montoldre_row
--pgAdmin ,
SELECT data ->> 'data-CNSSRFConfigMM3Hash32' AS CNSSRFConfigMM3Hash32
FROM connecsens.json_montoldre_row
GROUP BY CNSSRFConfigMM3Hash32;
-- Query5.2: Retrieve all  rows of 'servertimestampUTC' from  connecsens.json_montoldre_row
--pgAdmin ,
SELECT data ->> 'servertimestampUTC' AS date
FROM connecsens.json_montoldre_row
GROUP BY date;
-- Query5.3: Retrieve all rows of 'data-CNSSRFDataTypeName' from  connecsens.json_montoldre_row
--pgAdmin ,
SELECT data ->> 'data-CNSSRFDataTypeName' AS measureName
FROM connecsens.json_montoldre_row
GROUP BY measureName;
-- Query5.4: Retrieve all rows of 'applicationName'from  connecsens.json_montoldre_row
--pgAdmin ,
SELECT data ->> 'applicationName' AS applicationName
FROM connecsens.json_montoldre_row
GROUP BY applicationName;
-- Query5.5: Retrieve all rows of 'devEUI' from  connecsens.json_montoldre_row
--pgAdmin ,
SELECT data ->> 'devEUI' AS DeviceIdentifier
FROM connecsens.json_montoldre_row
GROUP BY DeviceIdentifier;


-- Query6: Retrieve all rows of 'data-node-timestampUTC' from connecsens.json_montoldre_row 
-- Query6 - 6.5  is the same us the query5-5.5
--pgAdmin ,Total rows: 119166
SELECT data ->> 'data-node-timestampUTC' AS Timestamp
FROM connecsens.json_montoldre_row
GROUP BY Timestamp;
-- Query6.1: Retrieve all rows of 'data-CNSSRFConfigMM3Hash32' from connecsens.json_montoldre_row
--pgAdmin ,Total rows: 50
SELECT data ->> 'data-CNSSRFConfigMM3Hash32' AS CNSSRFConfigMM3Hash32
FROM connecsens.json_montoldre_row
GROUP BY CNSSRFConfigMM3Hash32;
-- Query6.2: Retrieve all distinct rows of 'servertimestampUTC' from connecsens.json_montoldre_row
--pgAdmin ,Total rows: 122098
SELECT data ->> 'servertimestampUTC' AS date
FROM connecsens.json_montoldre_row
GROUP BY date;
-- Query6.3: Retrieve all distinct rows of 'data-CNSSRFDataTypeName' from connecsens.json_montoldre_row
--pgAdmin ,Total rows: 19
SELECT data ->> 'data-CNSSRFDataTypeName' AS CNSSRFDataTypeName
FROM connecsens.json_montoldre_row
GROUP BY CNSSRFDataTypeName;
-- Query6.4: Retrieve all distinct rows of 'applicationName' from connecsens.json_montoldre_row
--pgAdmin ,Total rows: 1
SELECT data ->> 'applicationName' AS applicationName
FROM connecsens.json_montoldre_row
GROUP BY applicationName;
-- Query6.5: Retrieve all distinct rows of 'devEUI' from connecsens.json_montoldre_row
--pgAdmin ,Total rows: 10
SELECT data ->> 'devEUI' AS DeviceIdentifier
FROM connecsens.json_montoldre_row
GROUP BY DeviceIdentifier;


-- Query7: Calculate the average of 'data-temperature' from the connecsens.json_montoldre_row 
--pgAdmin ,
SELECT 
       AVG((data ->> 'data-temperature')::float) AS AverageTemperature,
       COUNT(data ->> 'devEUI' )AS DeviceIdentifierCOUNT
FROM connecsens.json_montoldre_row
-- Query7.1: Calculate the average 'data-node-batteryVoltage 'from the connecsens.json_montoldre_row 
--pgAdmin ,
SELECT    
       AVG((data ->> 'data-node-batteryVoltage')::float) AS AverageBatteryVoltage,
       COUNT(data ->> 'devEUI' )AS DeviceIdentifierCOUNT
FROM connecsens.json_montoldre_row
-- Query7.2: Calculate the average 'applicationID' from the connecsens.json_montoldre_row 
--pgAdmin ,
SELECT 
       AVG((data ->> 'applicationID')::float) AS AverageApplicationID,
       COUNT(data ->> 'devEUI' )AS DeviceIdentifierCOUNT
FROM 
    connecsens.json_montoldre_row;


-- Query8: Calculate the average of 'data-temperature' from the connecsens.json_montoldre_row 
SELECT data ->> 'devEUI' AS DeviceIdentifier, 
       AVG((data ->> 'data-temperature')::float) AS AverageTemperature,
       COUNT(data ->> 'devEUI' )AS DeviceIdentifierCOUNT
FROM connecsens.json_montoldre_row
GROUP BY DeviceIdentifier;
-- Query8.1: Calculate the average 'data-node-batteryVoltage' from the connecsens.json_montoldre_row-HWINFO
SELECT data ->> 'devEUI' AS DeviceIdentifier,    
       AVG((data ->> 'data-node-batteryVoltage')::float) AS AverageBatteryVoltage,
       COUNT(data ->> 'devEUI' )AS DeviceIdentifierCOUNT
FROM connecsens.json_montoldre_row
GROUP BY DeviceIdentifier;
-- Query8.2: Calculate the average 'applicationID' from the connecsens.json_montoldre_row 
SELECT data ->> 'devEUI' AS DeviceIdentifier, 
       AVG((data ->> 'applicationID')::float) AS AverageapplicationID,
       COUNT(data ->> 'devEUI' )AS DeviceIdentifierCOUNT
FROM connecsens.json_montoldre_row
GROUP BY DeviceIdentifier;


-- Query9: Calculate the SUM of 'data-temperature' from the connecsens.json_montoldre_row 
SELECT 
       SUM((data ->> 'data-temperature')::float) AS sumTemperature,
       COUNT(data ->> 'devEUI' )AS DeviceIdentifierCOUNT
FROM connecsens.json_montoldre_row;
-- Query9.1: Calculate the SUM 'data-node-batteryVoltage' from the connecsens.json_montoldre_row 
SELECT    
       SUM((data ->> 'data-node-batteryVoltage')::float) AS sumBatteryVoltage,
       COUNT(data ->> 'devEUI' )AS DeviceIdentifierCOUNT
FROM connecsens.json_montoldre_row;
-- Query9.2: Calculate the SUM 'applicationID' ' for each 'devEUI' 
SELECT  
       SUM((data ->> 'applicationID')::float) AS sumApplicationID,
       COUNT(data ->> 'devEUI' )AS DeviceIdentifierCOUNT
FROM connecsens.json_montoldre_row;


-- Query10: Calculate the SUM of 'data-temperature' from the connecsens.json_montoldre_row 
SELECT data ->> 'devEUI' AS DeviceIdentifier,
       SUM((data ->> 'data-temperature')::float) AS AverageTemperature,
       COUNT(data ->> 'devEUI' )AS DeviceIdentifierCOUNT
FROM connecsens.json_montoldre_row
GROUP BY DeviceIdentifier;
-- Query10.1: Calculate the SUM 'data-node-batteryVoltage' from the connecsens.json_montoldre_row 
SELECT data ->> 'devEUI' AS DeviceIdentifier,    
       SUM((data ->> 'data-node-batteryVoltage')::float) AS AverageBatteryVoltage,
       COUNT(data ->> 'devEUI' )AS DeviceIdentifierCOUNT
FROM connecsens.json_montoldre_row
GROUP BY DeviceIdentifier;
-- Query10.2: Calculate the SUM 'applicationID' from the connecsens.json_montoldre_row 
SELECT data ->> 'devEUI' AS DeviceIdentifier,    
       SUM((data ->> 'applicationID')::float) AS AverageapplicationID,
       COUNT(data ->> 'devEUI' )AS DeviceIdentifierCOUNT
FROM connecsens.json_montoldre_row
GROUP BY DeviceIdentifier;


-- Query11: Calculate the MIN of 'data-temperature'from the connecsens.json_montoldre_row 
SELECT 
       MIN(data ->> 'data-temperature'),
       COUNT(data ->> 'devEUI' )AS DeviceIdentifierCOUNT
FROM connecsens.json_montoldre_row;
-- Query11.1: Calculate the MIN 'data-node-batteryVoltage ' for each 'devEUI' 
SELECT    
       MIN(data ->> 'data-node-batteryVoltage') ,
       COUNT(data ->> 'devEUI' )AS DeviceIdentifierCOUNT
FROM connecsens.json_montoldre_row;
-- Query11.2: Calculate the MIN 'applicationID' ' for each 'devEUI' 
SELECT 
       MIN(data ->> 'applicationID'),
       COUNT(data ->> 'devEUI' )AS DeviceIdentifierCOUNT
FROM 
    connecsens.json_montoldre_row;



-- Query12: Calculate the MIN of 'data-temperature' from the connecsens.json_montoldre_row 
SELECT data ->> 'devEUI' AS DeviceIdentifier,
       MIN((data ->> 'data-temperature')::float) AS AverageTemperature,
       COUNT(data ->> 'devEUI' )AS DeviceIdentifierCOUNT
FROM connecsens.json_montoldre_row
GROUP BY DeviceIdentifier;
-- Query12.1: Calculate the MIN 'data-node-batteryVoltage 'from the connecsens.json_montoldre_row 
SELECT data ->> 'devEUI' AS DeviceIdentifier,    
       MIN((data ->> 'data-node-batteryVoltage')::float) AS AverageBatteryVoltage,
       COUNT(data ->> 'devEUI' )AS DeviceIdentifierCOUNT
FROM connecsens.json_montoldre_row
GROUP BY DeviceIdentifier;
-- Query12.2: Calculate the MIN 'applicationID' from the connecsens.json_montoldre_row 
SELECT data ->> 'devEUI' AS DeviceIdentifier,    
       MIN((data ->> 'applicationID')::float) AS AverageapplicationID,
       COUNT(data ->> 'devEUI' )AS DeviceIdentifierCOUNT
FROM connecsens.json_montoldre_row
GROUP BY DeviceIdentifier;


-- Query13: Calculate the MAX of 'data-temperature' from the connecsens.json_montoldre_row  
SELECT 
       MAX(data ->> 'data-temperature') AS maxTemperature
FROM connecsens.json_montoldre_row;
-- Query13.1: Calculate the MAX 'data-node-batteryVoltage' from the connecsens.json_montoldre_row 
SELECT    
       MAX(data ->> 'data-node-batteryVoltage') AS maxBatteryVoltage
FROM connecsens.json_montoldre_row;
-- Query13.2: Calculate the MAX'applicationID' from the connecsens.json_montoldre_row 
SELECT 
       MAX(data ->> 'applicationID') AS maxApplicationID
FROM 
    connecsens.json_montoldre_row;


-- Query14: Calculate the MAX of 'data-temperature' from the connecsens.json_montoldre_row 
SELECT data ->> 'devEUI' AS DeviceIdentifier,
       MAX((data ->> 'data-temperature')::float) AS maxTemperature,
       COUNT(data ->> 'devEUI' )AS DeviceIdentifierCOUNT
FROM connecsens.json_montoldre_row
GROUP BY DeviceIdentifier;
-- Query14.1: Calculate the MAX 'data-node-batteryVoltage' from the connecsens.json_montoldre_row 
SELECT data ->> 'devEUI' AS DeviceIdentifier,    
       MAX((data ->> 'data-node-batteryVoltage')::float) AS maxBatteryVoltage,
       COUNT(data ->> 'devEUI' )AS DeviceIdentifierCOUNT
FROM connecsens.json_montoldre_row
GROUP BY DeviceIdentifier;
-- Query14.2: Calculate the MAX 'applicationID' from the connecsens.json_montoldre_row 
SELECT data ->> 'devEUI' AS DeviceIdentifier,    
       MAX((data ->> 'applicationID')::float) AS maxApplicationID,
       COUNT(data ->> 'devEUI' )AS DeviceIdentifierCOUNT,
FROM connecsens.json_montoldre_row
GROUP BY DeviceIdentifier;


--Query15: CAST
SELECT data ->> 'data-temperature'
FROM 
    connecsens.json_montoldre_row
WHERE 
    CAST(data ->> 'data-temperature' AS float) IS NOT NULL;
--Query15.1: CAST
SELECT data ->> 'data-node-batteryVoltage'
FROM 
    connecsens.json_montoldre_row
WHERE 
    CAST(data ->> 'data-node-batteryVoltage' AS float) IS NOT NULL;

--Query15.2: CAST
SELECT data ->> 'applicationID'
FROM 
    connecsens.json_montoldre_row
WHERE 
    CAST(data ->> 'applicationID' AS integer) IS NOT NULL;


--Query16: CAST with GROUPBY
SELECT data->> 'data-temperature' AS temperature
FROM 
    connecsens.json_montoldre_row
WHERE 
    CAST(data ->> 'data-temperature' AS float) IS NOT NULL
GROUP BY temperature;
--Query16.1: CAST with GROUPBY
SELECT data->> 'data-node-batteryVoltage' AS batteryVoltage
FROM 
    connecsens.json_montoldre_row
WHERE 
    CAST(data ->> 'data-node-batteryVoltage' AS float) IS NOT NULL
GROUP BY batteryVoltage;
--Query16.2: CAST with GROUPBY
SELECT data->> 'applicationID' AS applicationID
FROM 
    connecsens.json_montoldre_row
WHERE 
    CAST(data ->> 'applicationID' AS float) IS NOT NULL
GROUP BY applicationID;



--Query17:JOIN Total rows: 2235825 ,Query complete 00:00:38.651-HWINFO
SELECT json_montoldre_row.data, json_file.file_name
FROM connecsens.json_montoldre_row
JOIN connecsens.json_file ON json_montoldre_row.file_id = json_file.id;

--Query17.0: JOIN Total rows: 2235825 ,Query complete 00:00:38.651
SELECT json_montoldre_row.data, json_file.file_name
FROM connecsens.json_montoldre_row
JOIN connecsens.json_file ON json_montoldre_row.file_id = json_file.id
LIMIT 1000;


--Query17.1:JOIN-not used in the experiment
SELECT json_montoldre_row.line_number, json_file.app_name
FROM connecsens.json_montoldre_row
JOIN connecsens.json_file ON json_montoldre_row.file_id = json_file.id;
--Query17.2: JOIN -not used in the experiment 
SELECT json_montoldre_row.geo_point, json_file.date_insert
FROM connecsens.json_montoldre_row
JOIN connecsens.json_file ON json_montoldre_row.file_id = json_file.id;

--Query17.3 split  json_montoldre_row table in  two based on the applicationID and combine them by their 'devEUI'
--pgAdmin ,Total rows: 1000 ,Query complete 00:00:27.599
CREATE TEMP TABLE json_montoldre_row_part1 AS
SELECT data, file_id, data ->> 'devEUI' AS devEUI
FROM connecsens.json_montoldre_row WHERE file_id % 2 = 0;
CREATE TEMP TABLE json_montoldre_row_part2 AS
SELECT data, file_id, data ->> 'devEUI' AS devEUI
FROM connecsens.json_montoldre_row WHERE file_id % 2 = 1;

SELECT p1.data, json_file.file_name
FROM json_montoldre_row_part1 p1
LEFT JOIN json_montoldre_row_part2 p2 ON p1.devEUI = p2.devEUI
JOIN connecsens.json_file ON p1.file_id = json_file.id --INNER JOIN
LIMIT 1000;
 
-- Query18: Addition
SELECT  data ->> 'data-temperature' AS Temperature,
    ((data ->> 'data-temperature')::float + 5) AS TemperaturePlusFive     
FROM connecsens.json_montoldre_row
-- Query18.1:Addition
SELECT  data ->> 'data-node-batteryVoltag' AS Temperature,
    ((data ->> 'data-node-batteryVoltag')::float + 5) AS TemperaturePlusFive     
FROM connecsens.json_montoldre_row
-- Query18.2: Addition
SELECT  data ->> 'applicationID' AS Temperature,
    ((data ->> 'applicationID')::float + 5) AS TemperaturePlusFive     
FROM connecsens.json_montoldre_row

-- Query19:Subtraction 
SELECT  data ->> 'data-temperature' AS temperature,
    ((data ->> 'data-temperature')::float - 5) AS temperatureMinusFive     
FROM connecsens.json_montoldre_row;
-- Query19.1:Subtraction 
SELECT  data ->> 'data-node-batteryVoltag' AS batteryVoltag,
    ((data ->> 'data-node-batteryVoltag')::float - 5) AS batteryVoltagMinusFive     
FROM connecsens.json_montoldre_row;
-- Query19.2:Subtraction 
SELECT  data ->> 'applicationID' AS temperature,
    ((data ->> 'applicationID')::float - 5) AS applicationIDminusFive     
FROM connecsens.json_montoldre_row;


-- Query20:Multiplication
SELECT  data ->> 'data-temperature' AS temperature,
    ((data ->> 'data-temperature')::float * 5) AS TemperatureMultiplyFive     
FROM connecsens.json_montoldre_row;
-- Query20.1:Multiplication
SELECT  data ->> 'data-node-batteryVoltag' AS Temperature,
    ((data ->> 'data-node-batteryVoltag')::float * 5) AS batteryVoltagMultiplyFive    
FROM connecsens.json_montoldre_row;
-- Query20.2:Multiplication
SELECT  data ->> 'applicationID' AS applicationID,
    ((data ->> 'applicationID')::float * 5) AS applicationIDMultiplyFive     
FROM connecsens.json_montoldre_row;


-- Query21: Division 
SELECT  data ->> 'data-temperature' AS temperature,
    ((data ->> 'data-temperature')::float / 5) AS temperatureDivideFive     
FROM connecsens.json_montoldre_row;
-- Query21.1:Division 
SELECT  data ->> 'data-node-batteryVoltag' AS batteryVoltag,
    ((data ->> 'data-node-batteryVoltag')::float / 5) AS batteryVoltagDivideFive   
FROM connecsens.json_montoldre_row;
-- Query21.2:Division 
SELECT  data ->> 'applicationID' AS applicationID,
    ((data ->> 'applicationID')::float / 5) AS applicationIDDiveFive     
FROM connecsens.json_montoldre_row;


