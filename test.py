import pandas as pd

import database as db
import visualisation as vis
import colours as col
import state as st

circuits_data = pd.read_csv('circuits.csv', sep=',')        # nacteni tabulky pomoci knihovny pandas, separator = ','
races_data = pd.read_csv('races.csv', sep=',')
drivers_data = pd.read_csv('drivers.csv', sep=',')
results_data = pd.read_csv('results.csv', sep=',')
lap_times_data = pd.read_csv('lap_times.csv', sep=',')
constructors_data = pd.read_csv('constructors.csv', sep=',')
sprint_data = pd.read_csv('sprint_results.csv', sep=',')
status_data = pd.read_csv('status.csv', sep=',')
qualifying_data = pd.read_csv('qualifying.csv', sep=',')


year = 2021
round_id = 21
gp = db.GrandPrix(races_data, year, round_id, results_data, lap_times_data)
print(gp.race_info('year'))
print(gp.race_info('round'))
print('#####')
colours = col.Colours(constructors_data)
constructors = gp.constructors_per_race(True)
drivers = gp.drivers_per_race()
gp_name = {'name': str(gp.race_name()), 'year': year}

sprints = db.Sprint(races_data, 2021, sprint_data, 19)
print(sprints.is_sprint())
print(sprints.lap_count())
print(sprints.drivers_per_race())
print(sprints.constructors_per_race())
print(sprints.constructors_per_race(True))
print(sprints.driver_race_time(815))
print(sprints.driver_race_time(815, False))
print(sprints.driver_race_time(815, False, status_data))

print('-----')

for item in sprints.drivers_per_race():
    drv = db.Driver(drivers_data, item)
    print(f'{drv.driver_name(True)}: {sprints.driver_race_time(item, False, status_data)}')

print('-----')

status = db.Status(status_data)
print(status.status(76))

print('-----')

quali = db.Qualifying(races_data, 2021, qualifying_data, 20)
drivers = quali.drivers_per_race()
print(quali.race_info('raceId'))
print(quali.drivers_per_race())
print(quali.constructors_per_race(True))

for item in drivers:
    print(quali.driver_lap_times(item))

#lap_times = []
#for item in drivers:
#    lap_times.append(gp.driver_lap_times(item))

#constructor_names = []
#constructor_colours = []
#for i in range(len(constructors)): #tento if uz neni potreba, nahrazeno vylepsenou metodou constructor_info
#    const = db.Constructors(constructors_data, constructors[i])
    #constructor_names.append(const.constructor_info('ref'))
    #colours = col.Colours(const.constructor_info('ref'))
    #constructor_colours.append(colours.colours_per_constructor())

#vis.visualisation(lap_times, 100, gp_name, constructor_colours)
#test_laptimes_average = st.RaceState(lap_times)
#print(test_laptimes_average.race_state())

#print(lap_times)
#cleanup = st.LaptimesCleanup(lap_times)
#lap_clean = cleanup.remove_empty_lists()

#vis.visualisation(lap_clean, 100, gp_name, constructor_colours)



#test_laptimes_average = st.RaceState(lap_clean)
#lap_removed = cleanup.time_remove(2.5)
#avg = cleanup.average()

#print(test_laptimes_average.race_state(avg))
#print(f'CLEAN: {lap_removed} :CLEAN LAPS END')
#print(f'AVERAGE: {test_laptimes_average.average()} :AVERAGE TEST END\n')

#print(constructors)
#print(lap_clean)
#print(lap_removed)
#print(type('name'))


#vis.visualisation(lap_times, 100, gp_name, constructor_colours)
#vis.visualisation(lap_clean, 100, gp_name, constructor_colours)

#const1 = db.Constructors(constructors_data, 1)
#const2 = db.Constructors(constructors_data, 'mclaren')
#const3 = db.Constructors(constructors_data, [1, 2])
#const4 = db.Constructors(constructors_data, 1.1)

#print(const1.constructor_info('ref'))
#print(const2.constructor_info('ref'))
#print(const3.constructor_info('ref'))
#print(const4.constructor_info('ref'))

#const_test = db.Constructors(constructors_data, constructors)
#print(const_test.constructor_info('ref'))

circ = db.Circuit(circuits_data, 1)
print(circ.sorted())