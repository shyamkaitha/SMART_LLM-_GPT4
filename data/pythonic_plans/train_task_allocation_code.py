# EXAMPLE 1 - Task Description: Wash the fork. 
# GENERAL TASK DECOMPOSITION
# Independent subtasks:
# SubTask 1: Wash the Fork. (Skills Required: GoToObject, PickupObject, PutObject, SwitchOn, SwitchOff)
# We can perform SubTask 1 

# CODE
def wash_fork(robot_list):
    # robot_list = [robot1]
    # 0: SubTask 1: Wash the Fork
    # 1: Go to the Fork using robot1.
    GoToObject(robot_list[0],'Fork')
    # 2: Pick up the Fork using robot1.
    PickupObject(robot_list[0],'Fork')
    # 3: Go to the Sink using robot1.
    GoToObject(robot_list[0],'Sink')
    # 4: Put the Fork inside the Sink using robot1.
    PutObject(robot_list[0],'Fork', 'Sink')
    # 5: Switch on the Faucet to clean the Fork using robot1.
    SwitchOn(robot_list[0],'Faucet')
    # 6: Wait for a while to let the Fork clean.
    time.sleep(5)
    # 7: Switch off the Faucet using robot1.
    SwitchOff(robot_list[0],'Faucet')

# Execute SubTask 1
wash_fork([robots[0]])
# Task wash the fork is done

# TASK ALLOCATION
robots = [{'name': 'robot1', 'skills': ['GoToObject', 'OpenObject', 'CloseObject', 'BreakObject', 'SliceObject', 'SwitchOn', 'SwitchOff', 'DropHandObject', 'ThrowObject', 'PushObject', 'PullObject'],'mass': 2}, {'name': 'robot2', 'skills': ['GoToObject', 'OpenObject', 'CloseObject', 'BreakObject', 'SliceObject', 'PickupObject', 'PutObject', 'SwitchOn', 'SwitchOff', 'DropHandObject', 'ThrowObject', 'PushObject', 'PullObject'],'mass': 2}]
# SOLUTION
# All the robots DONOT share the same set and number (no_skills) of skills & all objects have different masses. In this case where all robots have different sets of skills and objects have different mass - Focus on Task Allocation based on Robot Skills alone. 
# Analyze the skills required for each subtask and the skills each robot possesses. In this scenario, we have one main subtasks: 'Wash the Fork'.
# For the 'Wash the Fork' subtask, it requires 'GoToObject', 'PickupObject', 'PutObject', 'SwitchOn', and 'SwitchOff' skills. In this case, Robot 2 has all these skills.  
# No teams are required since SubTasks can be performed with individual robots as explained above. The 'Wash the Fork' subtask is assigned Robot 2. 

# Code Solution 
def wash_fork(robot_list):
    # robot_list = [robot1]
    # 0: SubTask 2: Wash the Fork
    # 1: Go to the Fork using robot1.
    GoToObject(robot_list[0],'Fork')
    # 2: Pick up the Fork using robot1.
    PickupObject(robot_list[0],'Fork')
    # 3: Go to the Sink using robot1.
    GoToObject(robot_list[0],'Sink')
    # 4: Put the Fork inside the Sink using robot1
    PutObject(robot_list[0],'Fork', 'Sink')
    # 5: Switch on the Faucet to clean the Fork using robot1
    SwitchOn(robot_list[0],'Faucet')
    # 6: Wait for a while to let the Fork clean using robot1.
    time.sleep(5)
    # 7: Switch off the Faucet using robot1
    SwitchOff(robot_list[0],'Faucet')
# Perform SubTask 1 with robot2
wash_fork([robots[1]])
# Task wash the fork is done


# EXAMPLE 2 - Task Description: Put tomato in fridge 
# GENERAL TASK DECOMPOSITION
# Independent subtasks:
# SubTask 1: Put Tomato in Fridge. (Skills Required: GoToObject, PickupObject, OpenObject, PutObject, CloseObject)
# We can perform SubTask 1.

# CODE
def put_tomato_in_fridge():
    # 0: SubTask 1: Put Tomato in Fridge
    # 1: Go to the Tomato.
    GoToObject('Tomato')
    # 2: Pick up the Tomato.
    PickupObject('Tomato')
    # 3: Go to the Fridge.
    GoToObject('Fridge')
    # 4: Open the Fridge.
    OpenObject('Fridge')
    # 5: Put the Tomato in the Fridge.
    PutObject('Tomato', 'Fridge')
    # 6: Close the Fridge.
    CloseObject('Fridge')
# Perform SubTask 1
task1_thread = threading.Thread(target=put_tomato_in_fridge)
# Start executing SubTask 1
task1_thread.start()
# Task Put tomato in fridge is done

# TASK ALLOCATION
robots = [{'name': 'robot1', 'skills': ['GoToObject', 'OpenObject', 'CloseObject', 'BreakObject', 'SliceObject', 'PickupObject', 'PutObject', 'SwitchOn', 'SwitchOff', 'DropHandObject', 'ThrowObject', 'PushObject', 'PullObject'],'mass': 4}, {'name': 'robot2', 'skills': ['GoToObject', 'OpenObject', 'CloseObject', 'BreakObject', 'SliceObject', 'PickupObject', 'PutObject', 'SwitchOn', 'SwitchOff', 'DropHandObject', 'ThrowObject', 'PushObject', 'PullObject'],'mass': 1}, {'name': 'robot3', 'skills': ['GoToObject', 'OpenObject', 'CloseObject', 'BreakObject', 'SliceObject', 'PickupObject', 'PutObject', 'SwitchOn', 'SwitchOff', 'DropHandObject', 'ThrowObject', 'PushObject', 'PullObject'],'mass': 2}]
# SOLUTION
# All the robots share the same set and number of skills (no_skills) & all objects DONOT have same mass. In this case where all objects have different mass, and robots have same sets of skills- Focus on Task Allocation based on Mass alone. 
# Analyze the mass required for each object being PickedUp by the 'PickupObject' skill, and the mass capacity each robot possesses. In this scenario, we have one main subtasks: 'Put Tomato in Fridge.'.
# For the 'Put Tomato in Fridge.' subtask, mass of the Tomato is 4. Hence the subtask can be performed by any robot with mass capacity greater than or equal to 4. In this case, Robots 1 has a mass capacity = 4.
# No teams are required since SubTasks can be performed with individual robots as explained above. The 'Put Tomato in Fridge.' subtask is assigned to Robot 1. 

# Code Solution 
def put_tomato_in_fridge(robot_list):
    # robot_list = [robot1]
    # 0: SubTask 1: Put Tomato in Fridge
    # 1: Go to the Tomato using robot1.
    GoToObject(robot_list,'Tomato')
    # 2: Pick up the Tomato using robot1.
    PickupObject(robot_list,'Tomato')
    # 3: Go to the Fridge using robot1.
    GoToObject(robot_list,'Fridge')
    # 4: Open the Fridge using robot1.
    OpenObject(robot_list,'Fridge')
    # 5: Put the Tomato in the Fridge using robot1.
    PutObject(robot_list,'Tomato', 'Fridge')
    # 6: Close the Fridge using robot1.
    CloseObject(robot_list,'Fridge')
# Perform SubTask 1 
put_tomato_in_fridge([robots[0]])

# Task Put tomato in fridge is done


# EXAMPLE 3 - Task Description: Slice the Potato 
# GENERAL TASK DECOMPOSITION
# Independent subtasks:
# SubTask 1: Slice the Potato. (Skills Required: GoToObject, PickupObject, SliceObject, PutObject)
# We can execute SubTask 1 first.

# CODE
def slice_potato():
    # 0: SubTask 1: Slice the Potato
    # 1: Go to the Knife.
    GoToObject('Knife')
    # 2: Pick up the Knife.
    PickupObject('Knife')
    # 3: Go to the Potato.
    GoToObject('Potato')
    # 4: Slice the Potato.
    SliceObject('Potato')
    # 5: Go to the countertop.
    GoToObject('CounterTop')
    # 6: Put the Knife back on the CounterTop.
    PutObject('Knife', 'CounterTop')
# Execute SubTask 1
slice_potato()
# Task fry sliced potato is done


# TASK ALLOCATION
robots = [{'name': 'robot1', 'skills': ['GoToObject', 'OpenObject', 'CloseObject', 'BreakObject', 'SliceObject'],'mass': 2}, {'name': 'robot2', 'skills': ['GoToObject', 'OpenObject', 'CloseObject', 'BreakObject', 'SwitchOn', 'SwitchOff', 'DropHandObject', 'ThrowObject', 'PushObject', 'PullObject'],'mass': 2}, {'name': 'robot3', 'skills': ['GoToObject', 'OpenObject', 'CloseObject', 'BreakObject', 'PickupObject', 'PutObject', 'DropHandObject'],'mass': 2}]
# SOLUTION
# All the robots DONOT share the same set and number of skills (no_skills) & all objects have different masses. In this case where all robots have different sets of skills and objects have different mass - Focus on Task Allocation based on Robot Skills alone. 
# Analyze the skills required for each subtask and the skills each robot possesses. In this scenario, we have one main subtasks: 'Slice the Potato'.
# For the 'Slice the Potato' subtask, it can be performed by any robot with 'GoToObject', 'PickupObject', 'SliceObject' and 'PutObject' skills. However, no individual robot has all these skills. This is a skill gap that needs to be addressed. Form a team of robots. The skills of the team must be 'GoToObject', 'PickupObject', 'SliceObject' and 'PutObject' skills. Team of Robots 1 and 3 have all the skills required where robot 1 has the 'SliceObject' skill and Robot 3 has the 'GoToObject', 'PickupObject', and 'PutObject' skills.
# Teams are required since SubTasks can't be performed with individual robots as explained above. The 'Slice the Potato' subtask is assigned to team of Robots 1 and 3. 

# Code Solution
def slice_potato(robot_list):
    # robot_list = [robot1,robot3]
    # 0: SubTask 1: Slice the Potato
    # 1: Go to the Knife  using robot3.
    GoToObject(robot_list[1],'Knife')
    # 2: Pick up the Knife using robot3.
    PickupObject(robot_list[1],'Knife')
    # 3: Go to the Potato using robot3.
    GoToObject(robot_list[1],'Potato')
    # 4: Slice the Potato using robot3.
    SliceObject(robot_list[1],'Potato')
    # 5: Go to the countertop using robot3.
    GoToObject(robot_list[1],'CounterTop')
    # 6: Put the Knife back on the CounterTop using robot3.
    PutObject(robot_list[1],'Knife', 'CounterTop')
# Execute SubTask 1
slice_potato([robots[0],robots[2]])
# Task fry sliced potato is done


# EXAMPLE 4 - Task Description: Throw the fork in the trash
# GENERAL TASK DECOMPOSITION
# Independent subtasks:
# SubTask 1: Pick up the Fork. (Skills Required: GoToObject, PickupObject)
# SubTask 2: Throw the Fork in the Trash. (Skills Required: GoToObject, ThrowObject)
# We can execute SubTask 1 first and then SubTask 2.

# CODE
def pick_up_fork():
    # 0: SubTask 1: Pick up the Fork
    # 1: Go to the Fork.
    GoToObject('Fork')
    # 2: Pick up the Fork.
    PickupObject('Fork')

def throw_fork_in_trash():
    # 0: SubTask 2: Throw the Fork in the Trash
    # 1: Go to the GarbageCan.
    GoToObject('GarbageCan')
    # 2: Throw the Fork in the GarbageCan.
    ThrowObject('Fork')

# Execute SubTask 1
pick_up_fork()

# Execute SubTask 2
throw_fork_in_trash()

# Task throw the fork in the trash is done


# TASK ALLOCATION
robots = [{'name': 'robot1', 'skills': ['GoToObject', 'OpenObject', 'CloseObject', 'BreakObject', 'SliceObject', 'PickupObject', 'PutObject', 'SwitchOn', 'SwitchOff', 'DropHandObject', 'ThrowObject', 'PushObject', 'PullObject'],'mass': 3}, {'name': 'robot2', 'skills': ['GoToObject', 'OpenObject', 'CloseObject', 'BreakObject', 'SliceObject', 'PickupObject', 'PutObject', 'SwitchOn', 'SwitchOff', 'DropHandObject', 'ThrowObject', 'PushObject', 'PullObject'],'mass': 2}, {'name': 'robot3', 'skills': ['GoToObject', 'OpenObject', 'CloseObject', 'BreakObject', 'SliceObject', 'PickupObject', 'PutObject', 'SwitchOn', 'SwitchOff', 'DropHandObject', 'ThrowObject', 'PushObject', 'PullObject'],'mass': 2}]
# SOLUTION
# All the robots share the same set and number of skills (no_skills) & all objects DONOT have same mass. In this case where all objects have different mass, and robots have same sets of skills- Focus on Task Allocation based on Mass alone. 
# Analyze the mass required for each object being PickedUp by the 'PickupObject' skill, and the mass capacity each robot possesses. In this scenario, we have two main subtasks: 'Pick up the Fork' and 'Throw the Fork in the Trash'.
# For the 'Pick up the Fork' subtask, mass of the Fork is 5. Hence the subtask can be performed by any robot with mass capacity greater than or equal to 5. However, no individual robot has mass capacity of 5. This is a mass gap that needs to be addressed. Form a team of robots. The combined mass capacity of the team must be greater than or equal to 5. Team of Robots 1 and 2 have the mass capacity required where robot1 has mass capacity of 3 and where robot2 has mass capacity of 2 , this gives a combined mass capacity of 5.
# For the 'Throw the Fork in the Trash' subtask, mass of the Fork is 5. Hence the subtask can be performed by any robot with mass capacity greater than or equal to 5. However, no individual robot has mass capacity of 5. This is a mass gap that needs to be addressed. Form a team of robots. The combined mass capacity of the team must be greater than or equal to 5. Team of Robots 1 and 3 have the mass capacity required where robot1 has mass capacity of 3 and where robot3 has mass capacity of 2 , this gives a combined mass capacity of 5.
# Teams are required since SubTasks can't be performed with individual robots as explained above. The 'Pick up the Fork' subtask is assigned to team of Robots 1 and 2. The 'Throw the Fork in the Trash' subtask is assigned to team of Robots 1 and 3. 

# CODE Solution
def pick_up_fork(robot_list):
    # robot_list = [robot1,robot2]
    # 0: SubTask 1: Pick up the Fork
    # 1: Go to the Fork using robot1.
    GoToObject(robot_list[0],'Fork')
    # 2: Pick up the Fork using robot1.
    PickupObject(robot_list[0],'Fork')

def throw_fork_in_trash(robot_list):
    # robot_list = [robot1,robot3]
    # 0: SubTask 2: Throw the Fork in the Trash
    # 1: Go to the GarbageCan using robot1.
    GoToObject(robot_list[0],'GarbageCan')
    # 2: Throw the Fork in the GarbageCan using robot1.
    ThrowObject(robot_list[0],'Fork')

# Execute SubTask 1
pick_up_fork([robots[0],robots[1]])

# Execute SubTask 2
throw_fork_in_trash([robots[0],robots[2]])

# Task throw the fork in the trash is done

# EXAMPLE 4 - Task Description: Throw apple in trash (CORRECT ThrowObject usage - SAME ROBOT PATTERN)
# GENERAL TASK DECOMPOSITION
# Independent subtasks:
# SubTask 1: Throw Apple in Trash. (Skills Required: GoToObject, PickupObject, ThrowObject)
# We can perform SubTask 1 with single robot

# CODE
def throw_apple_in_trash(robot_list):
    # robot_list = [robot1]
    # 0: SubTask 1: Throw Apple in Trash
    # 1: Go to the Apple using robot1.
    GoToObject(robot_list[0],'Apple')
    # 2: Pick up the Apple using robot1.
    PickupObject(robot_list[0],'Apple')
    # 3: Go to the GarbageCan using robot1.
    GoToObject(robot_list[0],'GarbageCan')
    # 4: Throw the Apple using robot1 (ThrowObject takes only 2 arguments: robot and object)
    ThrowObject(robot_list[0],'Apple')

# Execute SubTask 1
throw_apple_in_trash([robots[0]])
# Task throw apple in trash is done

# EXAMPLE 5 - Task Description: Toast bread (SINGLE ROBOT approach)
# GENERAL TASK DECOMPOSITION
# Independent subtasks:
# SubTask 1: Toast Bread. (Skills Required: GoToObject, PickupObject, PutObject, SwitchOn, SwitchOff)
# We can perform SubTask 1 with single robot

# CODE
def toast_bread(robot_list):
    # robot_list = [robot1]
    # 0: SubTask 1: Toast Bread
    # 1: Go to the Bread using robot1.
    GoToObject(robot_list[0],'Bread')
    # 2: Pick up the Bread using robot1.
    PickupObject(robot_list[0],'Bread')
    # 3: Go to the Toaster using robot1.
    GoToObject(robot_list[0],'Toaster')
    # 4: Put the Bread in the Toaster using robot1.
    PutObject(robot_list[0],'Bread', 'Toaster')
    # 5: Switch on the Toaster using robot1.
    SwitchOn(robot_list[0],'Toaster')
    # 6: Wait for bread to toast.
    time.sleep(5)
    # 7: Switch off the Toaster using robot1.
    SwitchOff(robot_list[0],'Toaster')

# Execute SubTask 1
toast_bread([robots[0]])
# Task toast bread is done

def put_watch_and_keychain_in_drawer(robot_list):
    # robot_list = [robot1, robot2]
    # 0: SubTask 1: Put the Watch inside the drawer
    # 1: Go to the Watch using robot1.
    GoToObject(robot_list[0],'Watch')
    # 2: Pick up the Watch using robot1.
    PickupObject(robot_list[0],'Watch')
    # 3: Go to the Drawer using robot1.
    GoToObject(robot_list[0],'Drawer')
    # 4: Open the Drawer using robot1.
    OpenObject(robot_list[0],'Drawer')
    # 5: Put Watch in the Drawer using robot1
    PutObject(robot_list[0],'Watch', 'Drawer')
    # 6: Close Drawer using robot1
    CloseObject(robot_list[0],'Drawer')
    
    # 0: SubTask 2: Put the KeyChain inside the drawer
    # 1: Go to the KeyChain using robot2.
    GoToObject(robot_list[1],'KeyChain')
    # 2: Pick up the KeyChain using robot2.
    PickupObject(robot_list[1],'KeyChain')
    # 3: Go to the Drawer using robot2.
    GoToObject(robot_list[1],'Drawer')
    # 4: Open the Drawer using robot2.
    OpenObject(robot_list[1],'Drawer')
    # 5: Put KeyChain in the Drawer using robot2
    PutObject(robot_list[1],'KeyChain', 'Drawer')
    # 6: Close Drawer using robot2
    CloseObject(robot_list[1],'Drawer')

# Execute SubTask 1
put_watch_and_keychain_in_drawer([robots[0], robots[1]])
# Task put watch and keychain in drawer is done

def turn_on_sink_faucet_and_put_toilet_paper_in_trash(robot_list):
    # robot_list = [robot1, robot2]
    # 0: SubTask 1: Turn on Sink faucet
    # 1: Go to the Sink using robot1.
    GoToObject(robot_list[0],'Sink')
    # 2: Go to the Faucet using robot1.
    GoToObject(robot_list[0],'Faucet')
    # 3: Switch on the Faucet using robot1.
    SwitchOn(robot_list[0],'Faucet')
    
    # 0: SubTask 2: Put toilet paper in the trash
    # 1: Go to the ToiletPaper using robot2.
    GoToObject(robot_list[1],'ToiletPaper')
    # 2: Pick up the ToiletPaper using robot2.
    PickupObject(robot_list[1],'ToiletPaper')
    # 3: Go to the GarbageCan using robot2.
    GoToObject(robot_list[1],'GarbageCan')
    # 4: Put ToiletPaper in the GarbageCan using robot2.
    PutObject(robot_list[1],'ToiletPaper', 'GarbageCan')

# Execute SubTask 1
turn_on_sink_faucet_and_put_toilet_paper_in_trash([robots[0], robots[1]])
# Task turn on sink faucet and put toilet paper in trash is done

def put_lettuce_in_fridge(robot_list):
    # robot_list = [robot1]
    # 0: SubTask 1: Put Lettuce in the fridge
    # 1: Go to the Lettuce using robot1.
    GoToObject(robot_list[0],'Lettuce')
    # 2: Pick up the Lettuce using robot1.
    PickupObject(robot_list[0],'Lettuce')
    # 3: Go to the Fridge using robot1.
    GoToObject(robot_list[0],'Fridge')
    # 4: Open the Fridge using robot1.
    OpenObject(robot_list[0],'Fridge')
    # 5: Put Lettuce in the Fridge using robot1
    PutObject(robot_list[0],'Lettuce', 'Fridge')
    # 6: Close Fridge using robot1
    CloseObject(robot_list[0],'Fridge')

def put_potato_in_fridge(robot_list):
    # robot_list = [robot2]
    # 0: SubTask 2: Put Potato in the fridge
    # 1: Go to the Potato using robot2.
    GoToObject(robot_list[0],'Potato')
    # 2: Pick up the Potato using robot2.
    PickupObject(robot_list[0],'Potato')
    # 3: Go to the Fridge using robot2.
    GoToObject(robot_list[0],'Fridge')
    # 4: Open the Fridge using robot2.
    OpenObject(robot_list[0],'Fridge')
    # 5: Put Potato in the Fridge using robot2
    PutObject(robot_list[0],'Potato', 'Fridge')
    # 6: Close Fridge using robot2
    CloseObject(robot_list[0],'Fridge')

# Parallelize SubTask 1 and SubTask 2
task1_thread = threading.Thread(target=put_lettuce_in_fridge, args=([robots[0]],))
task2_thread = threading.Thread(target=put_potato_in_fridge, args=([robots[1]],))

# Start executing SubTask 1 and SubTask 2 in parallel
task1_thread.start()
task2_thread.start()

# Wait for both SubTask 1 and SubTask 2 to finish
task1_thread.join()
task2_thread.join()

# Task Put two vegetables in the fridge parallely is done