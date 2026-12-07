import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

class Visualisation:

    def __init__(self,laps_lists, speed, gp_name, colours):
        self.laps_lists = laps_lists
        self.speed = speed
        self.gp_name = gp_name
        self.colours = colours

        self.radius = 3     #polomer kruznice
        self.fps = 60            #FPS animace
        self.fig, self.ax = plt.subplots()
        self.points = []

        self.lap_times = [np.array(laps, dtype=float) / 1000 / self.speed for laps in self.laps_lists] #prevede cas z milisekund na sekundy 
        self.total_time = max(sum(laps) for laps in self.lap_times)
        self.average_time = np.mean(np.concatenate(self.lap_times))

    def visualisation(self):

        #nastaveni grafu
        self.fig.set_facecolor('#222222')  #barva pozadi cele vizualizace

        self.ax.set_title(f'{self.gp_name['name']} {self.gp_name['year']}', color='#EEEEEE', fontweight=700)
        self.ax.set_aspect('equal')
        self.ax.axis('off')

        self.ax.plot([self.radius - 0.5, self.radius + 0.5], [0, 0], 'r-', linewidth=5) #vytvoreni startovni cary

        theta = np.linspace(0, 2*np.pi, 200) #vytvori 200 bodu v rozmezi 0 az 2pi
        self.ax.plot(self.radius*np.cos(theta), self.radius*np.sin(theta), '#EEEEEE', linewidth=3) #vytvori kruznici

        for i in range(len(self.lap_times)): #vytvoreni bodu
            point, = self.ax.plot([], [], 'o', color=self.colours[i % len(self.colours)], markeredgecolor='#FFFFFF', markersize=10)
            self.points.append(point)
    

    def update(self, frame):
        #update polohy jednotlivych bodu

        time = frame / self.fps
        for i, laps in enumerate(self.lap_times):
            elapsed = 0

            for lap_time in laps:
                #zmena barvy pozadi 
                if i == 0 and time < elapsed + lap_time:
                    if lap_time > 2 * self.average_time:
                        self.fig.set_facecolor('#CC0000') #barva pozadi cele vizualizace
                        self.ax.set_title(f'RED FLAG', color='#EEEEEE', fontweight=700)

                    elif lap_time > 1.2 * self.average_time:
                        self.fig.set_facecolor('#F5C71A') #barva pozadi cele vizualizace
                        self.ax.set_title(f'SAFETY CAR', color='#EEEEEE', fontweight=700)

                    else:
                        self.fig.set_facecolor('#222222')  #barva pozadi cele vizualizace
                        self.ax.set_title(f'{self.gp_name['name']} {self.gp_name['year']}', color='#EEEEEE', fontweight=700) #nastaveni nadpisu
                
                if time < elapsed + lap_time:
                    time_in_lap = time - elapsed
                    break

                elapsed += lap_time

            else:
                #bod dokoncil vsechna kola
                angle = 2 * np.pi
                x = self.radius * np.cos(angle)
                y = self.radius * np.sin(angle)

                self.points[i].set_data([x], [y])
                continue

            angle = 2 * np.pi * time_in_lap / lap_time

            x = self.radius * np.cos(angle)
            y = self.radius * np.sin(angle)

            self.points[i].set_data([x], [y])

        return self.points,

    def animation(self):
        self.visualisation()
        animation = FuncAnimation(self.fig, self.update, frames=int(np.ceil(self.total_time * self.fps)) + 1, interval=1000/self.fps, blit=False, repeat=False)
        plt.show()

