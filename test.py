import pandas as pd

import database as db
import colours as col

circuits_data = pd.read_csv('circuits.csv', sep=',')        # nacteni tabulky pomoci knihovny pandas, separator = ','
races_data = pd.read_csv('races.csv', sep=',')
drivers_data = pd.read_csv('drivers.csv', sep=',')
results_data = pd.read_csv('results.csv', sep=',')
lap_times_data = pd.read_csv('lap_times.csv', sep=',')
constructors_data = pd.read_csv('constructors.csv', sep=',')
sprint_data = pd.read_csv('sprint_results.csv', sep=',')
status_data = pd.read_csv('status.csv', sep=',')
qualifying_data = pd.read_csv('qualifying.csv', sep=',')
driver_standings_data = pd.read_csv('driver_standings.csv', sep=',')

#testy tridy Circuit
circuit = db.Circuit(circuits_data, 12)

assert circuit.altitude() == 401
assert circuit.sorted()['name'].iloc[0] == 'Adelaide Street Circuit'

#testy tridy Season
season = db.Season(races_data, 2021)

assert season.race_id_per_season()[0] == 1051
assert len(season.race_id_per_season()) == 22
assert len(season.race_name_per_season()) == 22
assert season.race_name_per_season()[0] == 'Bahrain Grand Prix'
assert season.season_lenght() == 22
assert season.race_info('name')[0] == 'Qatar Grand Prix'
assert season.driver_standings(driver_standings_data)['driverId'].iloc[1] == 1

#testy tridy GrandPrix
gp = db.GrandPrix(races_data, 2021, 22, results_data, lap_times_data)

assert gp.grand_prix_id() == 1073
assert gp.lap_count() == 58
assert gp.driver_lap_times(1)[0] == 91686
assert gp.drivers_per_race()[1] == 1
assert gp.constructors_per_race()[0] == 9
assert gp.race_name() == 'Abu Dhabi Grand Prix'

#testy tridy Sprint
sprint = db.Sprint(races_data, 2021, sprint_data, 19)

assert sprint.is_sprint() == True
assert sprint.lap_count() == 24
assert sprint.drivers_per_race()[4] == 1
assert sprint.constructors_per_race()[1] == 9

#testy tridy Qualifying
quali = db.Qualifying(races_data, 2021, qualifying_data, 22)

assert quali.drivers_per_race()[1] == 1
assert quali.constructors_per_race()[0] == 9

#testy tridy Driver
driver = db.Driver(drivers_data, 1)

assert driver.driver_name(True) == 'Lewis Hamilton'

#testy tridy Constructors
const = db.Constructors(constructors_data, 1)

assert const.constructor_info('name') == 'McLaren'

#testy tridy Status
status = db.Status(status_data)
assert status.status(1) == 'Finished'

#testy tridy Colours
colours = col.Colours('mclaren')
assert colours.colours_per_constructor() == '#FF8000'

print("All Tests Passed Successfully!")