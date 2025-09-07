import math
import re
import shutil
import subprocess
import time
import threading
import cv2
import numpy as np
from ai2thor.controller import Controller
from scipy.spatial import distance
from typing import Tuple
from collections import deque
import random
import os
from glob import glob

def closest_node(node, nodes, no_robot, clost_node_location):
    crps = []
    distances = distance.cdist([node], nodes)[0]
    dist_indices = np.argsort(np.array(distances))
    for i in range(no_robot):
        pos_index = dist_indices[(i * 5) + clost_node_location[i]]
        crps.append (nodes[pos_index])
    return crps

def distance_pts(p1: Tuple[float, float, float], p2: Tuple[float, float, float]):
    return ((p1[0] - p2[0]) ** 2 + (p1[2] - p2[2]) ** 2) ** 0.5

def generate_video():
    frame_rate = 5
    # Only process the current log directory (where __file__ points to)
    current_log_dir = os.path.dirname(__file__)
    
    # Look for agent directories and top_view directory in the current log directory only
    agent_pattern = os.path.join(current_log_dir, "agent_*")
    top_view_pattern = os.path.join(current_log_dir, "top_view")
    
    # Process agent directories
    for imgs_folder in glob(agent_pattern):
        if os.path.isdir(imgs_folder):
            view = os.path.basename(imgs_folder)  # e.g., "agent_1", "agent_2"
            img_files = glob(f"{imgs_folder}/img_*.png")
            if img_files:
                command_set = ['ffmpeg', '-y', '-i',
                                    '{}/img_%05d.png'.format(imgs_folder), 
                                    '-framerate', str(frame_rate),
                                    '-pix_fmt', 'yuv420p',
                                    '{}/video_{}.mp4'.format(current_log_dir, view)]
                subprocess.call(command_set)
            else:
                print(f"No image files found in {imgs_folder}, skipping video generation.")
    
    # Process top_view directory
    if os.path.isdir(top_view_pattern):
        img_files = glob(f"{top_view_pattern}/img_*.png")
        if img_files:
            command_set = ['ffmpeg', '-y', '-i',
                                '{}/img_%05d.png'.format(top_view_pattern), 
                                '-framerate', str(frame_rate),
                                '-pix_fmt', 'yuv420p',
                                '{}/video_top_view.mp4'.format(current_log_dir)]
            subprocess.call(command_set)
        else:
            print(f"No image files found in {top_view_pattern}, skipping video generation.")
        


