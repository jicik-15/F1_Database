import pandas as pd
import sys

import database as db
import visualisation as vis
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


class Interface:

    def __init__(self):
        self.circuits_data = pd.read_csv('circuits.csv', sep=',')        # nacteni tabulky pomoci knihovny pandas, separator = ','
        self.races_data = pd.read_csv('races.csv', sep=',')
        self.drivers_data = pd.read_csv('drivers.csv', sep=',')
        self.results_data = pd.read_csv('results.csv', sep=',')
        self.lap_times_data = pd.read_csv('lap_times.csv', sep=',')
        self.constructors_data = pd.read_csv('constructors.csv', sep=',')
        self.sprint_data = pd.read_csv('sprint_results.csv', sep=',')
        self.status_data = pd.read_csv('status.csv', sep=',')
        self.qualifying_data = pd.read_csv('qualifying.csv', sep=',')
        self.driver_standings_data = pd.read_csv('driver_standings.csv', sep=',')

    def interface(self, repeat = False): # opakovani jednotliveho zadavani, pokud repeat = True
        #metoda pro vyber kategorii vstupem z klavesnice
        while True:
            print('')
            print(f'--- F1 Database ---\n\nCategories:\n1. Grand Prix\n2. Season results\n3. Circuits\n')
            selection = input('SELECT CATEGORY (1 - 3): ')
            if selection == '1':
                self.races_interface()

            elif selection == '2':
                self.season_interface()

            elif selection == '3':
                self.circuits_interface()

            elif selection == 'quit' or selection == 'QUIT' or selection == 'q' or selection == 'Q' or selection == 'exit':
                sys.exit(f'Quiting...')

            if repeat:
                continue
            else:
                break

    #Interfaces
    def races_interface(self, repeat = False):
        #metoda pro vyber podkategorii kategorie Grand Prix
        while True:

            print(f'\n*** Grand Prix ***') 
            year = input('SEASON (1950 - 2026): ') #vyber roku
            if year.isdigit():
                year = int(year)
            else:
                year = str(year)
                if year == 'exit' or year == 'EXIT':
                    print('Exiting...')
                    break
                else:
                    print(f'Wrong input...\nExiting...')
                    break

            if year < 1950 or year > 2026:
                print(f'Wrong year, no data for {year}...\nExiting...')
                break

            season = db.Season(self.races_data, year)
            race_names = season.race_name_per_season()
            for i, item in enumerate(race_names): #vypsani vsech velkych cen v danem roce
                print(f'{i+1}. {item}')
            print('')

            round = input(f'ROUND (1 - {i+1}): ') #volba konkretni velke ceny
            if round.isdigit():
                round = int(round)
            else:
                round = str(round)
                if round == 'exit' or round == 'EXIT':
                    print('Exiting...')
                    break
                else:
                    print(f'Wrong input...\nExiting...')
                    break

            if round < 1 or round > (i+1): #kontrola spravnosti vstupu
                print(f'Round {round} out of bounds...\nExiting...')
                break

            #volba vysledku souteznich casti
            sprint = db.Sprint(races_data, year, sprint_data, round)
            if sprint.is_sprint():
                print(f'1: Qualifying\n2: Sprint\n3: Race\nA: All Sessions\n')

                session = input('CHOOSE A SESSION [1/2/3/A]: ') #vstupni hodnota je 'str'
                print('')

                if session == '1':
                    print(f'Qualifying:')
                    self.session('Q', year, round)

                elif session == '2':
                    print(f'Sprint:')
                    self.session('S', year, round)

                elif session == '3':
                    print(f'Race:')
                    self.session('R', year, round)

                elif session == 'A' or session == 'a':
                    #print(f'All Sessions:')
                    print(f'Qualifying:')
                    self.session('Q', year, round)
                    print('')
                    print(f'Sprint:')
                    self.session('S', year, round)
                    print('')
                    print(f'Race:')
                    self.session('R', year, round)

                elif session == 'exit' or session == 'EXIT':
                    print('Exiting...')
                    break

                else:
                    print(f'Session index out of bounds...\nExiting...')
                    break
                    
            else:
                print(f'1: Qualifying\n2: Race\nA: All Sessions\n')

                session = input('CHOOSE A SESSION [1/2/A]: ')
                print('')
                        
                if session == '1':
                    print(f'Qualifying:')
                    self.session('Q', year, round)

                elif session == '2':
                    print(f'Race:')
                    self.session('R', year, round)

                elif session == 'A' or session == 'a':
                    #print(f'All Sessions:')
                    print(f'Qualifying:')
                    self.session('Q', year, round)
                    print('')
                    print(f'Race:')
                    self.session('R', year, round)

                elif session == 'exit' or session == 'EXIT':
                    print('Exiting...')
                    break

                else:
                    print(f'Session index out of bounds...\nExiting...')
                    break

            #kontrola pro vizualizaci
            if year >= 1982 and ((session == '2' and not sprint.is_sprint()) or session == '3' or session == 'a' or session == 'A'):
                visual = input('VISUALISATION? [y/N]: ')
                if visual == 'y' or visual == 'Y':
                    lap_times = []
                    gp = db.GrandPrix(races_data, year, round, results_data, lap_times_data)
                    drivers = gp.drivers_per_race()
                    for item in drivers:
                        lap_times.append(gp.driver_lap_times(item))                    
                    
                    constructors = gp.constructors_per_race(True)
                    const = db.Constructors(constructors_data, constructors)
                    constructor_ref = const.constructor_info('ref')

                    constructor_colours = []
                    for item in constructor_ref:
                        colours = col.Colours(item)
                        constructor_colours.append(colours.colours_per_constructor())
                    gp_name = {'name': str(gp.race_name()), 'year': year}

                    vis.visualisation(lap_times, 100, gp_name, constructor_colours)

            #kontrola podminky pro ukonceni cyklu
            input(f'\n*Press Enter to continue...')
            if repeat:
                continue
            else:
                break

            

    def season_interface(self, repeat = False):
        #metoda vypise konecne poradi jezdcu ve zvolene metode
        while True:

            print(f'\n*** Season Results ***')
            year = input('SEASON (1950 - 2026): ') #volba roku
            if year.isdigit():
                year = int(year)
            else:
                year = str(year)
                if year == 'exit' or year == 'EXIT':
                    print('Exiting...')
                    break
                else:
                    print(f'Wrong input...\nExiting...')
                    break

            if year < 1950 or year > 2026: #kontrola spravnosti roku
                print(f'Wrong year, no data for {year}...\nExiting...')
                break

            season = db.Season(races_data, year)
            standings = season.driver_standings(self.driver_standings_data)
            for item in standings['driverId']: #vypis vysledku
                drivers = db.Driver(drivers_data, item)
                print(f'{standings.loc[standings['driverId'] == item, 'positionText'].iloc[0]}. {drivers.driver_name(fullname=True)}: {standings.loc[standings['driverId'] == item, 'points'].iloc[0]} Points / {standings.loc[standings['driverId'] == item, 'wins'].iloc[0]} Wins')

            #kontrola podminky pro ukonceni cyklu
            input(f'\n*Press Enter to continue...')
            if repeat:
                continue
            else:
                break

    def circuits_interface(self, repeat = False):
        #metoda pro volbu podkategorii kategorie Circuits
        while True:
            print(f'\n*** Circuits ***')

            print(f'1: Locations\n2: Altitude\nA: Full Info\n')

            info = input('CHOOSE REQUESTED INFO [1/2/A]: ')
            print('')
                    
            if info == '1':
                print(f'Circuits:')
                self.circuits_info('L')

            elif info == '2':
                print(f'Altitude:')
                self.circuits_info('A')

            elif info == 'A' or info == 'a':
                print(f'Full Info:')
                self.circuits_info('F')

            else:
                print(f'Info index out of bounds...\nExiting...')
                break

        
            input(f'\n*Press Enter to continue...')
            
            #kontrola podminky pro ukonceni cyklu
            if repeat:
                continue
            else:
                break


    #Auxiliary methods
    def session(self, session_index, year, round):
        #metoda vypise vysledky jednotlivych souteznich casti podle vstupniho indexu
        if session_index == 'Q':
            quali = db.Qualifying(self.races_data, year, self.qualifying_data, round)
            constructors_list = quali.constructors_per_race(repeat=True)
            laptimes = []
            for i, item in enumerate(quali.drivers_per_race()):
                drivers = db.Driver(drivers_data, item)
                constructors = db.Constructors(constructors_data, constructors_list[i])
                laptimes.append(quali.driver_lap_times(item))
                if quali.driver_lap_times(item) is not None:
                    print(f'{i+1}. {drivers.driver_name(fullname=True)} ({constructors.constructor_info('name')}): {quali.driver_lap_times(item)}')
                else:
                    print(f'{i+1}. {drivers.driver_name(fullname=True)}: No Time')    

            if len(laptimes) == 0:
                print('No Qualifying Data Available...')

        if session_index == 'S':
            sprint = db.Sprint(self.races_data, year, self.sprint_data, round)
            constructors_list = sprint.constructors_per_race(repeat=True)
            for i, item in enumerate(sprint.drivers_per_race()):
                driver = db.Driver(drivers_data, item)
                constructors = db.Constructors(constructors_data, constructors_list[i])
                print(f'{i+1}. {driver.driver_name(fullname=True)} ({constructors.constructor_info('name')}): {sprint.driver_race_time(item, False, status_data)}')
        
        if session_index == 'R':
            race = db.GrandPrix(self.races_data, year, round, self.results_data, self.lap_times_data)
            constructors_list = race.constructors_per_race(repeat=True)
            for i, item in enumerate(race.drivers_per_race()):
                driver = db.Driver(drivers_data, item)
                constructors = db.Constructors(constructors_data, constructors_list[i])
                print(f'{i+1}. {driver.driver_name(fullname=True)} ({constructors.constructor_info('name')}): {race.driver_race_time(item, False, status_data)}')

    def circuits_info(self, index):
        #metoda vypise pozadovane info o okruzich podle vstupniho indexu
        if index == 'L':
            circuits = db.Circuit(circuits_data)
            sorting_category = 'name'
            circuits_sorted = circuits.sorted(sorting_index=sorting_category)
            for i, item in enumerate(circuits_sorted[sorting_category]):
                print(f'{i+1}. {circuits_sorted.loc[circuits_sorted[sorting_category] == item, 'name'].iloc[0]} - {circuits_sorted.loc[circuits_sorted[sorting_category] == item, 'location'].iloc[0]} / {circuits_sorted.loc[circuits_sorted[sorting_category] == item, 'country'].iloc[0]}')

        if index == 'A':
            circuits = db.Circuit(circuits_data)
            sorting_category = ['alt','name']
            circuits_sorted = circuits.sorted(sorting_index=sorting_category)
            for i, item in enumerate(circuits_sorted['circuitRef']):
                print(f'{i+1}. {circuits_sorted.loc[circuits_sorted['circuitRef'] == item, 'name'].iloc[0]} - {circuits_sorted.loc[circuits_sorted['circuitRef'] == item, 'alt'].iloc[0]} metres above sea level')


        if index == 'F':
            circuits = db.Circuit(circuits_data)
            sorting_category = 'name'
            circuits_sorted = circuits.sorted(sorting_index=sorting_category)
            for i, item in enumerate(circuits_sorted[sorting_category]):
                print(f'{i+1}. {circuits_sorted.loc[circuits_sorted[sorting_category] == item, 'name'].iloc[0]} - {circuits_sorted.loc[circuits_sorted[sorting_category] == item, 'location'].iloc[0]} / {circuits_sorted.loc[circuits_sorted[sorting_category] == item, 'country'].iloc[0]} - {circuits_sorted.loc[circuits_sorted[sorting_category] == item, 'alt'].iloc[0]} metres above sea level') 
                