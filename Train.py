LEVEL 1 – BASIC DATA REVIEW
1.1 – Dataset Overview

import pandas as pd
data = {
    "Train_No": [101, 102, 103, 104, 105],
    "Train_Name": ["Chennai Express", "Pandian Express", "Vaigai Express", "Rockfort Express", "Pearl City"],
    "Station": ["Chennai", "Madurai", "Chennai", "Trichy", "Chennai"],
    "Arrival": ["06:00", "08:00", "09:00", "10:00", "11:00"],
    "Departure": ["06:10", "08:10", "09:10", "10:10", "11:10"]
}
df = pd.DataFrame(data)
print(df)
print("Total Records:", df.shape[0])
print("Total Attributes:", df.shape[1])

---------
OUTPUT
---------
   Train_No        Train_Name  Station Arrival Departure
0       101   Chennai Express  Chennai   06:00     06:10
1       102   Pandian Express  Madurai   08:00     08:10
2       103    Vaigai Express  Chennai   09:00     09:10
3       104  Rockfort Express   Trichy   10:00     10:10
4       105        Pearl City  Chennai   11:00     11:10
Total Records: 5
Total Attributes: 5

1.2 – Starting and Ending Stations

import pandas as pd
data = {
    "Train_No": [101, 102, 103, 104, 105],
    "Train_Name": ["Chennai Express", "Pandian Express", "Vaigai Express", "Rockfort Express", "Pearl City"],
    "Starting_Station": ["Chennai", "Chennai", "Madurai", "Chennai", "Chennai"],
    "Ending_Station": ["Bangalore", "Madurai", "Chennai", "Trichy", "Tuticorin"]
}
df = pd.DataFrame(data)
print(df[["Train_Name", "Starting_Station", "Ending_Station"]])

-------------
OUTPUT
------------
         Train_Name Starting_Station Ending_Station
0   Chennai Express          Chennai      Bangalore
1   Pandian Express          Chennai        Madurai
2    Vaigai Express          Madurai        Chennai
3  Rockfort Express          Chennai         Trichy
4        Pearl City          Chennai      Tuticorin


1.3 – Number of Stops per Train

import pandas as pd
data = {
    "Train_Name": ["Chennai Express", "Pandian Express", "Vaigai Express", "Rockfort Express", "Pearl City"],
    "Stops": [8, 12, 6, 10, 9]
}
df = pd.DataFrame(data)
print(df)

------------
OUTPUT
-----------
         Train_Name  Stops
0   Chennai Express      8
1   Pandian Express     12
2    Vaigai Express      6
3  Rockfort Express     10
4        Pearl City      9

1.4 – Maximum and Minimum Stops per Train

print("Maximum Stops:")
print(df.loc[df["Stops"].idxmax()])
print("Minimum Stops:")
print(df.loc[df["Stops"].idxmin()])

------------
OUTPUT
-----------

Maximum Stops:
Train_Name    Pandian Express
Stops                      12
Name: 1, dtype: object
Minimum Stops:
Train_Name    Vaigai Express
Stops                      6
Name: 2, dtype: object

LEVEL 2 – SIMPLE DATA PROCESSING
2.1 – Standardizing Arrival and Departure Times

import pandas as pd
data = {
    "Train_Name": ["Chennai Express", "Pandian Express", "Vaigai Express"],
    "Arrival": ["6:00 AM", "8:30 AM", "10:00 AM"],
    "Departure": ["6:15 AM", "8:45 AM", "10:15 AM"]
}
df = pd.DataFrame(data)
df["Arrival"] = pd.to_datetime(df["Arrival"], format="%I:%M %p").dt.strftime("%H:%M")
df["Departure"] = pd.to_datetime(df["Departure"], format="%I:%M %p").dt.strftime("%H:%M")
print(df)

-----------
OUTPUT
-----------
        Train_Name Arrival Departure
0  Chennai Express   06:00     06:15
1  Pandian Express   08:30     08:45
2   Vaigai Express   10:00     10:15

2.2 – Calculate Total Journey Duration
import pandas as pd
data = {
    "Train_Name": ["Chennai Express", "Pandian Express", "Vaigai Express"],
    "Departure": ["06:15", "08:45", "10:15"],
    "Arrival": ["12:15", "14:45", "13:15"]
}
df = pd.DataFrame(data)
df["Departure"] = pd.to_datetime(df["Departure"], format="%H:%M")
df["Arrival"] = pd.to_datetime(df["Arrival"], format="%H:%M")
df["Duration"] = df["Arrival"] - df["Departure"]
print(df[["Train_Name", "Duration"]])

---------------
OUTPUT
-------------
        Train_Name        Duration
0  Chennai Express 0 days 06:00:00
1  Pandian Express 0 days 06:00:00
2   Vaigai Express 0 days 03:00:00

2.3 – Classify Routes as Short, Medium and Long
df["Route_Type"] = df["Duration"].apply(
    lambda x: "Short" if x < pd.Timedelta(hours=3)
    else "Medium" if x <= pd.Timedelta(hours=6)
    else "Long"
)
print(df[["Train_Name", "Duration", "Route_Type"]])

---------------
OUTPUT
--------------
        Train_Name        Duration Route_Type
0  Chennai Express 0 days 06:00:00     Medium
1  Pandian Express 0 days 06:00:00     Medium
2   Vaigai Express 0 days 03:00:00     Medium

2.4 – Station-wise Train Frequency
import pandas as pd
data = {
    "Train_Name": ["Chennai Express", "Pandian Express",
                   "Vaigai Express", "Rockfort Express"],
    "From": ["Chennai", "Chennai", "Madurai", "Chennai"],
    "To": ["Bangalore", "Madurai", "Chennai", "Trichy"]
}
df = pd.DataFrame(data)
frequency = pd.concat([df["From"], df["To"]]).value_counts()
print(frequency)

-----------------
OUTPUT
----------------
Chennai      4
Madurai      2
Bangalore    1
Trichy       1
Name: count, dtype: int64

LEVEL 3 – DATA QUALITY CHECKS
3.1 – Handling Missing Schedule Values
import pandas as pd
data = {
    "Train_Name": ["Chennai Express", "Pandian Express", "Vaigai Express"],
    "Arrival": ["06:00", None, "10:00"],
    "Departure": ["06:15", "08:45", None]
}
df = pd.DataFrame(data)
print("Before:")
print(df)
df = df.dropna()
print("\nAfter:")
print(df)

---------------
OUTPUT
--------------
Before:
        Train_Name Arrival Departure
0  Chennai Express   06:00     06:15
1  Pandian Express    None     08:45
2   Vaigai Express   10:00      None

After:
        Train_Name Arrival Departure
0  Chennai Express   06:00     06:15


3.2 – Removing Duplicate Train Records
import pandas as pd
data = {
    "Train_Name": ["Chennai Express", "Pandian Express",
                   "Chennai Express", "Vaigai Express"]
}
df = pd.DataFrame(data)
print("Before:")
print(df)
df = df.drop_duplicates()
print("\nAfter:")
print(df)

--------------
OUTPUT
--------------
Before:
        Train_Name
0  Chennai Express
1  Pandian Express
2  Chennai Express
3   Vaigai Express

After:
        Train_Name
0  Chennai Express
1  Pandian Express
3   Vaigai Express

3.3 – Verifying Station Order
data = {
    "Train_Name": ["Chennai Express", "Pandian Express"],
    "Station_Order": [
        "Chennai, Vellore, Bangalore",
        "Chennai, Trichy, Madurai"
    ]
}
df = pd.DataFrame(data)
df["Verification"] = df["Station_Order"].apply(
    lambda x: "Verified" if len(x.split(", ")) == len(set(x.split(", "))) else "Duplicate Found"
)
verified_df = df.copy()
print(verified_df)

---------------
OUTPUT
--------------
        Train_Name                Station_Order Verification
0  Chennai Express  Chennai, Vellore, Bangalore     Verified
1  Pandian Express     Chennai, Trichy, Madurai     Verified

3.4 – Saving Verified Dataset
schedule_data = {
    "Train_Name": ["Chennai Express", "Pandian Express",
                   "Vaigai Express", "Rockfort Express",
                   "Pearl City"],
    "From": ["Chennai", "Chennai", "Madurai", "Chennai", "Chennai"],
    "To": ["Bangalore", "Madurai", "Chennai", "Trichy", "Tuticorin"],
    "Departure": ["06:00 AM", "08:30 AM", "10:00 AM",
                  "11:00 AM", "07:00 PM"],
    "Arrival": ["12:00 PM", "03:30 PM", "01:00 PM",
                "04:00 PM", "05:00 AM"]
}
verified_schedule = pd.DataFrame(schedule_data)
verified_schedule.to_csv("verified_train_schedule.csv", index=False)
print("Train Schedule Dataset Saved Successfully!")
print(verified_schedule)

----------------
OUTPUT
----------------
Train Schedule Dataset Saved Successfully!
         Train_Name     From         To Departure   Arrival
0   Chennai Express  Chennai  Bangalore  06:00 AM  12:00 PM
1   Pandian Express  Chennai    Madurai  08:30 AM  03:30 PM
2    Vaigai Express  Madurai    Chennai  10:00 AM  01:00 PM
3  Rockfort Express  Chennai     Trichy  11:00 AM  04:00 PM
4        Pearl City  Chennai  Tuticorin  07:00 PM  05:00 AM


LEVEL 4 – BASIC ANALYSIS AND VISUALIZATION

4.1 – Comparing Average Journey Duration
import pandas as pd
data = {
    "Train_Name": ["Chennai Express", "Pandian Express",
                   "Vaigai Express", "Rockfort Express"],
    "Route_Type": ["Long", "Medium", "Short", "Medium"],
    "Duration_Hours": [8, 5, 2, 4]
}
df = pd.DataFrame(data)
average = df.groupby("Route_Type")["Duration_Hours"].mean()
print("Average Journey Duration:")
print(average)

-------------
OUTPUT
-------------
Average Journey Duration:
Route_Type
Long      8.0
Medium    4.5
Short     2.0
Name: Duration_Hours, dtype: float64

4.2 – Identifying High-Traffic Stations
import pandas as pd
data = {
    "From": ["Chennai", "Chennai", "Madurai", "Chennai"],
    "To": ["Bangalore", "Madurai", "Chennai", "Trichy"]
}
df = pd.DataFrame(data)
stations = pd.concat([df["From"], df["To"]])
frequency = stations.value_counts()
print("High Traffic Stations:")
print(frequency)
print("Top Station:", frequency.idxmax())

-----------------
OUTPUT
----------------
High Traffic Stations:
Chennai      4
Madurai      2
Bangalore    1
Trichy       1
Name: count, dtype: int64
Top Station: Chennai

4.3 – Creating Data Visualizations
import matplotlib.pyplot as plt
frequency.plot(kind="bar")
plt.title("Station-wise Train Frequency")
plt.xlabel("Stations")
plt.ylabel("Number of Trains")
plt.show()

4.4 – Summary of Observations
print("OBSERVATIONS")
print("1. Average Duration:")
print(average)
print("\n2. High Traffic Station:")
print(frequency.idxmax())
print("\n3. Station-wise Train Frequency:")
print(frequency)
print("\n4. Total Stations:", len(frequency))

-------------
OUTPUT
------------
OBSERVATIONS
1. Average Duration:
Route_Type
Long      8.0
Medium    4.5
Short     2.0
Name: Duration_Hours, dtype: float64

2. High Traffic Station:
Chennai

3. Station-wise Train Frequency:
Chennai      4
Madurai      2
Bangalore    1
Trichy       1
Name: count, dtype: int64

4. Total Stations: 4

LEVEL 5 – ADVANCED ANALYSIS AND VISUALIZATION
5.1 – Creating Pivot Tables for Station-wise Train Distribution
import pandas as pd
data = {
    "Station": ["Chennai", "Chennai", "Madurai",
                "Madurai", "Trichy"],
    "Route_Type": ["Short", "Long", "Short",
                   "Medium", "Medium"],
    "Train_Name": ["Train1", "Train2", "Train3",
                   "Train4", "Train5"]
}
df = pd.DataFrame(data)
pivot = pd.pivot_table(
    df,
    index="Station",
    columns="Route_Type",
    values="Train_Name",
    aggfunc="count",
    fill_value=0
)
print(pivot)

--------------
OUTPUT
--------------
Route_Type  Long  Medium  Short
Station                        
Chennai        1       0      1
Madurai        0       1      1
Trichy         0       1      0

5.2 – Creating Cross-Tabulations
import pandas as pd
data = {
    "Station": ["Chennai", "Chennai", "Madurai",
                "Madurai", "Trichy"],
    "Route_Type": ["Short", "Long", "Short",
                   "Medium", "Medium"]
}
df = pd.DataFrame(data)
result = pd.crosstab(df["Station"], df["Route_Type"])
print(result)

--------------
OUTPUT
-------------
Route_Type  Long  Medium  Short
Station                        
Chennai        1       0      1
Madurai        0       1      1
Trichy         0       1      0

5.3 – Visualizing Pivot Table and Cross-Tabulation Results
import matplotlib.pyplot as plt
pivot.plot(kind="bar")
plt.title("Station-wise Train Distribution")
plt.xlabel("Station")
plt.ylabel("Number of Trains")
plt.show()

5.4 – Summary of Advanced Insights
print("ADVANCED INSIGHTS")
print("1. Total Stations:", len(pivot.index))
print("2. Route Types:", len(pivot.columns))
print("3. Total Train Records:", pivot.sum().sum())
print("4. Highest Train Distribution Station:",
      pivot.sum(axis=1).idxmax())
print("\nPivot Table:")
print(pivot)
print("\nCross Tabulation:")
print(result)

-------------
OUTPUT
------------
ADVANCED INSIGHTS
1. Total Stations: 3
2. Route Types: 3
3. Total Train Records: 5
4. Highest Train Distribution Station: Chennai

Pivot Table:
Route_Type  Long  Medium  Short
Station                        
Chennai        1       0      1
Madurai        0       1      1
Trichy         0       1      0

Cross Tabulation:
Route_Type  Long  Medium  Short
Station                        
Chennai        1       0      1
Madurai        0       1      1
Trichy         0       1      0

LEVEL 6 – FINAL CAPSTONE PROJECT

Train Schedule Analysis and Interactive Route Enquiry System Using Python
import pandas as pd
data = {
    "Train_Name": ["Chennai Express", "Pandian Express",
                   "Vaigai Express", "Rockfort Express",
                   "Pearl City"],
    "From": ["Chennai", "Chennai", "Madurai",
             "Chennai", "Chennai"],
    "To": ["Bangalore", "Madurai", "Chennai",
           "Trichy", "Tuticorin"],
    "Departure": ["06:00 AM", "08:30 AM", "10:00 AM",
                  "11:00 AM", "07:00 PM"],
    "Arrival": ["12:00 PM", "03:30 PM", "01:00 PM",
                "04:00 PM", "05:00 AM"]
}
df = pd.DataFrame(data)
df["Departure"] = pd.to_datetime(
    df["Departure"], format="%I:%M %p"
)
df["Arrival"] = pd.to_datetime(
    df["Arrival"], format="%I:%M %p"
)
df["Duration"] = df["Arrival"] - df["Departure"]
df.loc[df["Duration"] < pd.Timedelta(0), "Duration"] += pd.Timedelta(days=1)
print(df[["Train_Name", "Duration"]])

--------------
OUTPUT
---------------
         Train_Name        Duration
0   Chennai Express 0 days 06:00:00
1   Pandian Express 0 days 07:00:00
2    Vaigai Express 0 days 03:00:00
3  Rockfort Express 0 days 05:00:00
4        Pearl City 0 days 10:00:00

start = input("Enter Starting Station: ").strip().title()
end = input("Enter Destination: ").strip().title()
result = df[
    (df["From"] == start) &
    (df["To"] == end)
]

if not result.empty:
    display_result = result.copy()
    display_result["Departure"] = display_result["Departure"].dt.strftime("%I:%M %p")
    display_result["Arrival"] = display_result["Arrival"].dt.strftime("%I:%M %p")
    display_result["Duration"] = display_result["Duration"].apply(
        lambda x: f"{int(x.total_seconds() // 3600)} hours"
    )

    print("\nAvailable Trains:")
    print(display_result[
        ["Train_Name", "Departure", "Arrival", "Duration"]
    ].to_string(index=False))
else:
    print("No Direct Trains Available")

-------------
OUTPUT
------------
Enter Starting Station: chennai
Enter Destination: madurai

Available Trains:
     Train_Name Departure  Arrival Duration
Pandian Express  08:30 AM 03:30 PM  7 hours
    print("No Direct Trains Available")
