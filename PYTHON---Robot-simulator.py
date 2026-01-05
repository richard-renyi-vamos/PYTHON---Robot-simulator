import pybullet as p
import pybullet_data
import time

# Connect to the simulator (GUI mode)
physicsClient = p.connect(p.GUI)

# Set the search path for standard assets (like planes and robots)
p.setAdditionalSearchPath(pybullet_data.getDataPath())

# Set gravity (essential for realistic physics)
p.setGravity(0, 0, -9.81)

# Load a floor and a basic R2D2-style robot
planeId = p.loadURDF("plane.urdf")
robotStartPos = [0, 0, 1]
robotId = p.loadURDF("r2d2.urdf", robotStartPos)

# Run the simulation loop
for i in range(10000):
    p.stepSimulation()
    time.sleep(1./240.)

p.disconnect()
