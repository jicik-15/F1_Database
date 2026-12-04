import pandas as pd
import sys

class Circuit:

    def __init__(self, database, id = 0):
        #database = circuits.csv
        self.database = database
        self.id = id
        self.circuit_id = id + 1    # jelikoz id okruhuu zacina na cisle 1, ale prvni radek ma index 0, pricitam k id +1
        self.name = database.loc[id, 'name']
        self.location = database.loc[id, 'location']
        self.country = database.loc[id, 'country']
        self.elevation = database.loc[id, 'alt']

    def __repr__(self):
        return f"The circuit {self.name} is located in {self.location} in {self.country} at the altitude of {self.elevation} meters."
    

    def altitude(self):
        # metoda najde nadmorskou vysku pro zvoleny okruh
        return self.database.loc[self.id,'alt']

    def sorted(self, sorting_index = 'circuitRef'): #OPRAVIT !!!
        #seradi seznam okruhu podle abecedy
        sorted_circuits = self.database.sort_values(by=sorting_index)
        return sorted_circuits

    def max_altitude(self):
        return self.database['alt'].max()

    def min_altitude(self):
        return self.database['alt'].min()

class Season:

    def __init__(self, database, year):
        #database = races_data (races.csv)
        self.database = database
        self.year = year
        self.circuits_id = []
        self.circuits_name = []


    def race_id_per_season(self):
        #metoda vrati id vsech zavodu v dane sezone
        race_id = []
        count = 0

        for i in range(len(self.database)):
            if count < 25: #aby se nemuselo prochazet cele pole, kdyz uz neni zadna pozadovana hodnota (max pocet zavodu v sezone je 24)
                if self.database.loc[i, 'year'] == self.year:
                    race_id.append(int(self.database.loc[i, 'raceId']))
                    count += 1
                else:
                    pass

        race_id.sort()
        return race_id
    

    def season_lenght(self):
        #vrati pocet zavodu v jedne sezone
        lenght = len(self.race_id_per_season())
        return lenght
    

    def race_name_per_season(self):
        #vrati nazev jednotlivych zavodu
        
        #id_list = self.race_id_per_season()
        gp_list = []
        round_list = [int(item) for item in self.race_info('round')] #vrati nesetrideny seznam jednotlivych rounds v dane sezone
        round_list.sort() #setridi seznam rounds

        for item in round_list:
            #pro dany rok vztvori list s nazvy jednotlivych GP
            gp_name = self.database.loc[(self.database['round'] == item) & (self.database['year'] == self.year), 'name'].iloc[0]
            gp_list.append(str(gp_name))

        return gp_list
    

    def race_info(self, requested_info):
        #vrati hodnoty libovolneho sloupce pro kazdy zavod v danem roce
        id_list = self.race_id_per_season()
        info_list = []

        for item in id_list:
            info = self.database.loc[self.database['raceId'] == item, requested_info].iloc[0]
            info_list.append(info)

        return info_list

    def driver_standings(self, driver_standings_data, round = 'Last'):
        #vrati celkove poradi jezdcu po danem zavode, defaultni nastaveni vraci poradi po poslednim zavode
        if round == 'Last':
            round = self.season_lenght()

        race = GrandPrix(self.database, self.year, round)
        race_id = race.grand_prix_id()
        standings = driver_standings_data.loc[driver_standings_data['raceId'] == race_id]
        standings['position'] = standings['position'].astype(int)
        standings = standings.sort_values(by='position')

        return standings


class GrandPrix(Season):

    def __init__(self, database, year, round, results_data=None, lap_times_data=None):
        #database zde reprezentuje races.csv, results_data a lap_times_data maji None, kvuli nasledujici dedicnosti tridy Sprint, ktera tato data nepotrebuje
        super().__init__(database, year)
        self.round = round
        self.results_data = results_data
        self.lap_times_data = lap_times_data
        if self.round > 24:
            print(f'Number of rounds exceeded. Maximum number of rounds in a season is 24.')
            sys.exit()

    def grand_prix_id(self):
        #urci 'raceId' konkretni velke ceny
        if self.round <= self.season_lenght():
            race_id = self.database.loc[(self.database['year'] == self.year) & (self.database['round'] == self.round), 'raceId'].iloc[0]
            return race_id

        else:
            print(f'Number of rounds exceeded. The {self.year} season had only {self.season_lenght()} rounds.')
            sys.exit()

    def lap_count(self):
        #urceni poctu odjetych kol v konkretnim zavode
        race_id = self.grand_prix_id()
        race = self.lap_times_data.loc[self.lap_times_data['raceId'] == race_id]
        
        return race['lap'].max()

    def driver_lap_times(self, driver_id, milliseconds = True):
        #vrati seznam obsahujici jednotlive casy na kolo, a to budto v milisekundach nebo v normalnim zapise casu (string)
        if self.year < 1982:
            print(f'Lap time data befor the year 1982 does not exist.')
            sys.exit()

        race_id = self.grand_prix_id()
        lap_times = []
        race_rows = self.lap_times_data.loc[(self.lap_times_data['raceId'] == race_id) & (self.lap_times_data['driverId'] == driver_id)] #najde radky, kde jsou splneny obe podminky
        for i in range(len(race_rows)):
            if milliseconds:
                lap_times.append(int(race_rows.iloc[i]['milliseconds'])) #prida do seznamu hodnotu 'milliseconds' pro radek 'i'
            
            elif milliseconds == False:
                lap_times.append(str(race_rows.iloc[i]['time'])) #prida do seznamu hodnotu 'time' pro radek 'i'

        return lap_times

    def driver_race_time(self, driver_id, milliseconds = True, status_data = None):
        #vrati celkovy cas daneho jezdce v danem zavode, pokud milliseconds = True, vrati cas v milisekundach, jinac vrati normalni cas (ztrata na leadera)
        race_id = self.grand_prix_id()
        if milliseconds:
            time = self.results_data.loc[(self.results_data['raceId'] == race_id) & (self.results_data['driverId'] == driver_id), 'milliseconds'].iloc[0]
        else:
            time = self.results_data.loc[(self.results_data['raceId'] == race_id) & (self.results_data['driverId'] == driver_id), 'time'].iloc[0]

        #pokud pilot zavod nedokonci, nema celkovy cas: to resi tato podminka
        if time != r'\N':
            return time
        elif milliseconds:
            return None
        else:
            if status_data is None:
                return self.results_data.loc[(self.results_data['raceId'] == race_id) & (self.results_data['driverId'] == driver_id), 'statusId'].iloc[0]
            else:
                st = Status(status_data)
                status_id = int(self.results_data.loc[(self.results_data['raceId'] == race_id) & (self.results_data['driverId'] == driver_id), 'statusId'].iloc[0])
                return st.status(status_id)

    def drivers_per_race(self):
        #vrati seznam pilotu v danem zavode
        race_id = self.grand_prix_id()
        drivers = []
        driver_rows = self.results_data.loc[self.results_data['raceId'] == race_id, 'driverId'] #najde sloupec s hodnotou 'driverId'
        for item in driver_rows:
            drivers.append(int(item))
    
        return drivers

    def constructors_per_race(self, repeat = False):
        #vrati seznam konstrukteru v danem zavode, pokud je repeat == False, vrati kazdeho konstruktora pouze jednou, pokud je True, vrati vsechny vyskyty vsech konstruktoru
        race_id = self.grand_prix_id()
        constructors = []
        constructor_rows = self.results_data.loc[self.results_data['raceId'] == race_id, 'constructorId'] #najde sloupec s hodnotou 'constructorId'
        if repeat == False:
            for item in constructor_rows:
                if item not in constructors:
                    constructors.append(int(item))

        elif repeat:
            for item in constructor_rows:
                constructors.append(int(item))

        return constructors

    def race_name(self):
        #vrati nazev konkretniho zavodu
        race_id = self.grand_prix_id()
        gp_name = self.database.loc[self.database['raceId'] == race_id, 'name'].iloc[0]
                
        return gp_name

    def race_info(self, requested_info):
        #vrati zvolenou hodnotu z datasetu
        race_id = self.grand_prix_id()
        info = self.database.loc[self.database['raceId'] == race_id, requested_info].iloc[0]
        return info

class Sprint(GrandPrix):

    def __init__(self, database, year, sprint_data, round):
        #database = races_data (races.csv)
        super().__init__(database, year, round)
        self.sprint_data = sprint_data
        self.race_id = self.grand_prix_id()

    def is_sprint(self):
        #kontroluje, jestli dana velka cena ma sprint
        if self.year < 2021:
            return False
        else:
            if self.race_id in self.sprint_data['raceId'].values:
                return True
            else:
                return False

    def lap_count(self):
        #urceni poctu kol v konkretnim sprinte
        if self.is_sprint():
            sprint = self.sprint_data.loc[self.sprint_data['raceId'] == self.race_id]
        
            return sprint['laps'].max()

    def drivers_per_race(self):
        #vrati seznam pilotu v danem sprintu
        if self.is_sprint():
            drivers = []
            driver_rows = self.sprint_data.loc[self.sprint_data['raceId'] == self.race_id, 'driverId'] #najde sloupec s hodnotou 'driverId'
            for item in driver_rows:
                drivers.append(int(item))
        
            return drivers

    def constructors_per_race(self, repeat = False):
        #vrati seznam konstrukteru v danem sprintu, pokud je repeat == False, vrati kazdeho konstruktora pouze jednou, pokud je True, vrati vsechny vyskyty vsech konstruktoru
        if self.is_sprint():
            constructors = []
            constructor_rows = self.sprint_data.loc[self.sprint_data['raceId'] == self.race_id, 'constructorId'] #najde sloupec s hodnotou 'constructorId'
            if repeat == False:
                for item in constructor_rows:
                    if item not in constructors:
                        constructors.append(int(item))
    
            elif repeat:
                for item in constructor_rows:
                    constructors.append(int(item))
    
            return constructors

    def driver_race_time(self, driver_id, milliseconds = True, status_data = None):
        #vrati celkovy cas daneho jezdce v danem sprinte, pokud milliseconds = True, vrati cas v milisekundach, jinac vrati normalni cas (ztrata na leadera)
        if self.is_sprint():
            if milliseconds:
                time = self.sprint_data.loc[(self.sprint_data['raceId'] == self.race_id) & (self.sprint_data['driverId'] == driver_id), 'milliseconds'].iloc[0]
            else:
                time = self.sprint_data.loc[(self.sprint_data['raceId'] == self.race_id) & (self.sprint_data['driverId'] == driver_id), 'time'].iloc[0]

            #pokud pilot zavod nedokonci, nema celkovy cas: to resi tato podminka
            if time != r'\N':
                return time
            elif milliseconds:
                return None
            else:
                if status_data is None:
                    return self.sprint_data.loc[(self.sprint_data['raceId'] == self.race_id) & (self.sprint_data['driverId'] == driver_id), 'statusId'].iloc[0]
                else:
                    st = Status(status_data)
                    status_id = int(self.sprint_data.loc[(self.sprint_data['raceId'] == self.race_id) & (self.sprint_data['driverId'] == driver_id), 'statusId'].iloc[0])
                    return st.status(status_id)

class Qualifying(GrandPrix):

    def __init__(self, database, year, quali_data, round):
        super().__init__(database, year, round)
        self.quali_data = quali_data
        self.race_id = self.grand_prix_id()

    def drivers_per_race(self):
        #vrati seznam pilotu v dane kvalifikaci
        drivers = []
        driver_rows = self.quali_data.loc[self.quali_data['raceId'] == self.race_id, 'driverId'] #najde sloupec s hodnotou 'driverId'
        for item in driver_rows:
            drivers.append(int(item))
    
        return drivers

    def constructors_per_race(self, repeat = False):
        #vrati seznam konstrukteru v dane kvalifikaci, pokud je repeat == False, vrati kazdeho konstruktora pouze jednou, pokud je True, vrati vsechny vyskyty vsech konstruktoru
        constructors = []
        constructor_rows = self.quali_data.loc[self.quali_data['raceId'] == self.race_id, 'constructorId'] #najde sloupec s hodnotou 'constructorId'
        if repeat == False:
            for item in constructor_rows:
                if item not in constructors:
                    constructors.append(int(item))

        elif repeat:
            for item in constructor_rows:
                constructors.append(int(item))

        return constructors

    def driver_lap_times(self, driver_id):
        #vrati nejlepsi cas jezdce v kvalifikaci
        if self.quali_data.loc[(self.quali_data['raceId'] == self.race_id) & (self.quali_data['driverId'] == driver_id), 'q3'].iloc[0] != r'\N' :
            return self.quali_data.loc[(self.quali_data['raceId'] == self.race_id) & (self.quali_data['driverId'] == driver_id), 'q3'].iloc[0]
        
        elif self.quali_data.loc[(self.quali_data['raceId'] == self.race_id) & (self.quali_data['driverId'] == driver_id), 'q2'].iloc[0] != r'\N' :
            return self.quali_data.loc[(self.quali_data['raceId'] == self.race_id) & (self.quali_data['driverId'] == driver_id), 'q2'].iloc[0]

        elif self.quali_data.loc[(self.quali_data['raceId'] == self.race_id) & (self.quali_data['driverId'] == driver_id), 'q1'].iloc[0] != r'\N' :        
            return self.quali_data.loc[(self.quali_data['raceId'] == self.race_id) & (self.quali_data['driverId'] == driver_id), 'q1'].iloc[0]

        else:
            return None
    
    

class Driver:
    #trida zpracuje databazi drivers.csv a vytahne z ni pozadovane hodnoty

    def __init__(self, database, driver):
        self.database = database
        self.driver = driver

        row = self.database.loc[database['driverId'] == driver].iloc[0] #vrati prvni hodnotu z radku, kde hodnota 'driverId' == driver

        self.driver_id = row['driverId']
        self.driver_ref = row['driverRef']
        self.driver_number = row['number']
        self.driver_code = row['code']
        self.forename = row['forename']
        self.surname = row['surname']
        self.birthday = row['dob']
        self.nationality = row['nationality']

    def __repr__(self):
        return f'{self.forename} {self.surname} is a {self.nationality} driver. Their racing number is {self.driver_number}.'

    def driver_name(self, fullname = False):
        if fullname:
            return (self.forename + ' ' + self.surname)
        else:
            return self.driver_ref
        

class Constructors:
    #trida zpracuje databazi constructors.csv a vytahne z ni data

    def __init__(self, constructors_data, constructor):
        #init tridy Constructors, jako vstupni promenna constructor muze byt bud id Konstruktora nebo jeho referencni jmeno(viz constructors.csv)
        self.constructors_data = constructors_data
        self.constructor = constructor

    def constructor_info(self, requested_info):
        if isinstance(self.constructor, list): #kontroluje, zdali je promenna self.constructor typu list
            info = []
            for item in self.constructor:
                if requested_info == 'id':
                    info.append(self.constructors_data.loc[(self.constructors_data['constructorId'] == item) | (self.constructors_data['constructorRef'] == item), 'constructorId'].iloc[0])
                
                if requested_info == 'name':
                    info.append(self.constructors_data.loc[(self.constructors_data['constructorId'] == item) | (self.constructors_data['constructorRef'] == item), 'name'].iloc[0])
                
                if requested_info == 'ref':
                    info.append(self.constructors_data.loc[(self.constructors_data['constructorId'] == item) | (self.constructors_data['constructorRef'] == item), 'constructorRef'].iloc[0])

        elif isinstance(self.constructor, (str, int)): #kontroluje, zdali je promenna self.constructor typu str nebo int
            if requested_info == 'id':
                info = self.constructors_data.loc[(self.constructors_data['constructorId'] == self.constructor) | (self.constructors_data['constructorRef'] == self.constructor), 'constructorId'].iloc[0]

            if requested_info == 'name':
                info = self.constructors_data.loc[(self.constructors_data['constructorId'] == self.constructor) | (self.constructors_data['constructorRef'] == self.constructor), 'name'].iloc[0]

            if requested_info == 'ref':
                info = self.constructors_data.loc[(self.constructors_data['constructorId'] == self.constructor) | (self.constructors_data['constructorRef'] == self.constructor), 'constructorRef'].iloc[0]

        else:
            info = []
            print(f'Wrong type')

        return info



class Career(GrandPrix):

    def __init__(self, database, driver_id):
        self.database = database
        self.driver = driver_id


class Status:

    def __init__(self, status_data):
        self.status_data = status_data

    def status(self,status_id):
        return self.status_data.loc[self.status_data['statusId'] == status_id, 'status'].iloc[0]