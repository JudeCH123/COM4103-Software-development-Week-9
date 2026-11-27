# data lists
customerListMonthOne = [
    "Ali", "Ben", "Ali", "Dana", "Cara", "Ben"
]

customerListMonthTwo = [
    "Ali", "Ella", "Ben", "Frank", "Cara", "Ben"
]
# make a list into a set conversion
monthOneCustomers = set(customerListMonthOne)
monthTwoCustomers = set(customerListMonthTwo)

# booking data Tuples (customer id / station name / datatype / durationhours)
bookingData = [
    ("Ali", "StationA", "Weekday", 2),
    ("Ben", "StationB", "Weekend", 1),
    ("Ali", "StationA", "Weekday", 3),
    ("Cara", "StationC", "Weekday", 2),
    ("Ella", "StationB", "Weekend", 2)
]
loyalCustomers = {"Ali", "Cara"}

#define the variables we want
regularCustomers = monthOneCustomers.intersection(monthTwoCustomers)
allCustomers = monthOneCustomers.union(monthTwoCustomers)
newCustomers = monthTwoCustomers.difference(monthOneCustomers)
inactiveCustomers = monthOneCustomers.difference(monthTwoCustomers)

print(" ")
print("Customer Analysis")
print("Unique customer amount:", len(allCustomers))
print("Loyal customers:", loyalCustomers)
print("Regular customers:", regularCustomers)
print("New customers:", newCustomers)
print("Inactive customers:", inactiveCustomers)

#additional checks
print(" ")
print("Set checks")
print("Loyal customer subset:",
      loyalCustomers.issubset(allCustomers))
print("All customers superset of loyal customers:",
      allCustomers.issuperset(loyalCustomers))
print("New and inactive customers disjoint:",
      newCustomers.isdisjoint(inactiveCustomers))

# set into list / tuple
customerList = list(allCustomers)
customerTuple = tuple(allCustomers)

print("Customer List:", customerList)
print("Customer Tuple:", customerTuple)

# Tuple demonstration
print(" ")
print("Booking data")

firstBooking = bookingData[0]
print("First booking:", firstBooking)

#indexing (0 = first slot, 1 = second slot. etcetcetc)
print("Customer:", firstBooking[0])
print("Station:", firstBooking[1])
print("Day type:", firstBooking[2])
print("Hours:", firstBooking[3])

#unpacking the tuple
customer, station, dayType, duration = firstBooking

print(" ")
print("Tuple unpacked:")
print(customer)
print(station)
print(dayType)
print(duration)

#station analytics dictionary use
print(" ")
print("Station analytics")

stationActivity = {}
for booking in bookingData:
    customer, station, dayType, duration = booking

    stationActivity.setdefault(station, 0)
    stationActivity[station] += 1

print("Bookings per station:")
for station, visits in stationActivity.items():
    print(station, ":", visits)

#most active station
mostActiveStation = max(
    stationActivity,
    key=stationActivity.get
)

print(" ")
print("Most active station:", mostActiveStation)

#customer hours dictionary use
customerHours = {}
for booking in bookingData:
    customer, station, dayType, duration = booking

    customerHours[customer] = (
        customerHours.get(customer, 0) + duration
    )
print(" ")
print("Customer hours:")
for customer, hours in customerHours.items():
    print(customer, ":", hours)

#Required dictionary methods
print(" ")
print("Dictionary methods")

hoursCopy = customerHours.copy()
print("Copy:", hoursCopy)

hoursCopy.update({"Frank": 4})
print("After Update:", hoursCopy)

print("Keys:", list(hoursCopy.keys()))

print("Values:", list(hoursCopy.values()))

rewardStatus = dict.fromkeys(allCustomers, "Standard")
print("FromKeys:", rewardStatus)

removedCustomer = hoursCopy.pop("Frank")
print("Removed Value:", removedCustomer)

lastItem = hoursCopy.popitem()
print("PopItem:", lastItem)

tupleSet = {
    ("StationA", 2),
    ("StationB", 2),
    ("StationC", 1)
}
stationDictionary = dict(tupleSet)

print("Tuple Set To Dictionary:",
      stationDictionary)

keyList = list(customerHours.keys())
valueList = list(customerHours.values())
itemSet = set(customerHours.items())

print("Key List:", keyList)
print("Value List:", valueList)
print("Item Set:", itemSet)

temporaryDictionary = customerHours.copy()
temporaryDictionary.clear()
print("Cleared Dictionary:",
      temporaryDictionary)

# loyalty analytics
print(" ")
print("Loyalty customers")

for customer in loyalCustomers:
    if customer in customerHours:
        print(
            customer,
            "qualifies for loyalty rewards"
        )

#Final report
print(" ")
print("CITYBIKEGO summary report")

print("Total Unique Customers:",
      len(allCustomers))

print("New Customers:",
      list(newCustomers))

print("Regular Customers:",
      list(regularCustomers))

print("Inactive Customers:",
      list(inactiveCustomers))

print("Station Activity:",
      stationActivity)

print("Busiest Station:",
      mostActiveStation)