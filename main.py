import matplotlib.pyplot as plt
import math
import time
import random 
from Rockets import falcon, starship, saturn

print ("Choose the rocket that will be taking flight today:")
print ("1. Falcon 9")
print ("2. Starship")
print ("3. Saturn V")
while True:
    choice = input("Enter the serial number of the rocket you'd like to test:")
    if choice == "1" :
        rocket = falcon
        break
        
    elif choice == "2" :
        rocket = starship
        break

    elif choice == "3" :
        rocket = saturn
        break

    else:
        print("That is an invalid choice.")


# Defining Variables

t = 0
radius = 6371000
x = 0
y = radius
h = 0
earth_x = 0
earth_y = 0
g0 = 9.806
rho0 = 1.225
c = 0.3
dt = 0.1 
v_y = 0
v_x = 0
wind_v = random.randint(-30, 30)
theta = math.radians(90)
phi = math.atan2(x,y)
turn_rate = math.radians(0.5)
time_data = []
altitude_data = []
xvelocity_data = []
yvelocity_data = []
nvelocity_data = []
drag_data = []
range_data = []
liftoff = True
burnout = False
airborne = False
kicked = False

time.sleep(1)

print (f"You have chosen {rocket.name}. Flight will begin shortly.")
time.sleep(1)
print (f"Winds blowing at {wind_v} m/s.")
time.sleep(1)
print ("All systers online")
time.sleep(1)
print ("Initiating launch sequence")
time.sleep(1)
print ("Engaging thrusters")
time.sleep(1)

print ("The rocket will launch in T-minus ")
time.sleep(1)

for i in reversed(range(1, 4)):
    print (f"{i}")
    time.sleep(1)

while liftoff and t < 600 :
    stage = rocket.stages[rocket.current_stage]
    if stage.fuelmass >0:
        burn = min(stage.fuelmass, stage.fuelrate*dt)
        thrust = stage.thrust * burn/(stage.fuelrate*dt)
        stage.fuelmass -= burn

    else:
        thrust = 0

    totalmass = rocket.mass + sum(s.fuelmass for s in rocket.stages)
    rho = rho0*math.exp(-h/8500)
    wind_y = -wind_v*math.sin(phi)
    wind_x = wind_v*math.cos(phi)
    vrel_x = v_x - wind_x
    vrel_y = v_y - wind_y
    vrel = math.hypot(vrel_x, vrel_y)
    drag_x = 0.5*rho*c*rocket.area*vrel*vrel_x
    drag_y = 0.5*rho*c*rocket.area*vrel*vrel_y
    g = g0*(radius / (h +radius))**2
    gravity_x = g * x/(h + radius)
    gravity_y = g * y/(h + radius)

    Fnet_y = thrust*math.sin(theta - phi) - drag_y - totalmass*gravity_y
    Fnet_x = thrust*math.cos(theta - phi) - drag_x - totalmass*gravity_x
    a_y = Fnet_y/totalmass
    a_x = Fnet_x/totalmass
    v_y += a_y*dt
    v_x += a_x*dt
    y += v_y*dt
    x += v_x*dt 
    phi = math.atan2(x,y)
    ground_range = radius*phi
    h = math.sqrt(x**2 + y**2) - radius
    v_net = math.sqrt(v_x**2 + v_y**2)

    if h > 10:
        airborne = True

    if h <= 0:
        r = math.hypot(x, y)
        v_radial = (v_x*x + v_y*y) / r        
        if v_radial <= 0:                      
            impact_speed = v_net
            x *= radius / r                    
            y *= radius / r
            v_x = v_y = 0
            h = 0
            if airborne:
                if impact_speed > 5:         
                    print(f"Crashed at {impact_speed:.1f} m/s at t = {t:.1f} s")
                else:
                    print(f"Landed at {impact_speed:.1f} m/s at t = {t:.1f} s")
                break

# Not realistic, only for testing purpose - Pitch program
    
    if h > 1500 and theta > math.radians(30):
        theta = max(math.radians(30), theta - turn_rate * dt)      

    print (f"Time: {t:.1f} | "
        f"Velocity Y: {v_y:.1f} m/s | "
        f"Velocity X: {v_x:.1f} m/s | "
        f"Total Mass: {totalmass:.1f} | "
        f"Force Y: {Fnet_y:.1f} | "
        f"Thrust: {thrust:.1f} | "
        f"Altitude: {h:.1f} | "
        f"Range: {ground_range:.1f} | "
        f"Remaining fuel: {stage.fuelmass:.1f} " 
    )

    t += dt
# Stage Separation
    if stage.fuelmass <= 0:
            if len(rocket.stages) - 1 > rocket.current_stage:
                print (f"Stage {rocket.current_stage + 1} has no remaining fuel.")
                rocket.mass -= stage.bodymass
                rocket.current_stage += 1
                print("Stage", rocket.current_stage + 1, "active")

            else: 
                if not burnout:
                    print("Final stage has run out of fuel")
                    burnout = True

                

            

    time_data.append(t)
    altitude_data.append(h/1000)
    xvelocity_data.append(v_x)
    yvelocity_data.append(v_y)
    nvelocity_data.append(v_net)
    drag_data.append(drag_y)
    range_data.append(ground_range/1000)


# Graphs

plt.plot(range_data, altitude_data, label="Altitude")
plt.xlabel("Range (km)")
plt.ylabel("Altitude (km)")
plt.title(f"{rocket.name}: Altitude vs Range")
plt.show()




