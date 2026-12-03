import pandas as pd
import sys

import database as db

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

    def interface(self, repeat = False): #DODELAT opakovani jednotliveho zadavani, pokud repeat = True
        while True:

            print('')
            print(f'--- F1 Database ---\n')
            year = int(input('SEASON (1950 - 2026): '))
            if year < 1950 or year > 2026:
                sys.exit(f'Wrong year, no data for {year}...\nExiting...')

            season = db.Season(self.races_data, year)
            race_names = season.race_name_per_season()
            for i, item in enumerate(race_names):
                print(f'{i+1}. {item}')
            print('')

            round = int(input(f'ROUND (1 - {i+1}): '))
            if round < 1 or round > (i+1):
                sys.exit(f'Round {round} out of bounds...\nExiting...')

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

                else:
                    sys.exit(f'Session index out of bounds...\nExiting...')
                    
            else:
                print(f'1: Qualifying\n2: Race\nA: All Sessions\n')

                session = input('CHOOSE A SESSION [1/2/A]: ')
                        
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

                else:
                    sys.exit(f'Session index out of bounds...\nExiting...')
            

            if repeat:
                continue
            else:
                break

    def session(self, session_index, year, round):
        if session_index == 'Q':
            quali = db.Qualifying(self.races_data, year, self.qualifying_data, round)
            for item in quali.drivers_per_race():
                drivers = db.Driver(drivers_data, item)
                print(f'{drivers.driver_name(True)}: {quali.driver_lap_times(item)}')

        if session_index == 'S':
            sprint = db.Sprint(self.races_data, year, self.sprint_data, round)
            for item in sprint.drivers_per_race():
                driver = db.Driver(drivers_data, item)
                print(f'{driver.driver_name(True)}: {sprint.driver_race_time(item, False, status_data)}')
        
        if session_index == 'R':
            race = db.GrandPrix(self.races_data, year, round, self.results_data, self.lap_times_data)
            for item in race.drivers_per_race():
                driver = db.Driver(drivers_data, item)
                print(f'{driver.driver_name(True)}: {race.driver_race_time(item, False, status_data)}')
        
                




#test
itf = Interface()
itf.interface()