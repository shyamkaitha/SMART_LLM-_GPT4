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
import logging
import sys
import contextlib

# Thread-safe logging suppression for AI2Thor multi-agent execution
@contextlib.contextmanager
def suppress_ai2thor_logging():
    """Context manager to suppress AI2Thor logging conflicts in multi-threaded environments"""
    # Store original logging levels
    original_levels = {}
    ai2thor_loggers = [
        'ai2thor',
        'ai2thor.controller', 
        'ai2thor.server',
        'ai2thor.platform',
        'ai2thor.util'
    ]
    
    # Suppress AI2Thor logging
    for logger_name in ai2thor_loggers:
        logger = logging.getLogger(logger_name)
        original_levels[logger_name] = logger.level
        logger.setLevel(logging.CRITICAL)
    
    # Suppress stderr temporarily
    original_stderr = sys.stderr
    try:
        sys.stderr = open(os.devnull, 'w')
        yield
    finally:
        # Restore original logging levels
        for logger_name, level in original_levels.items():
            logging.getLogger(logger_name).setLevel(level)
        # Restore stderr
        sys.stderr.close()
        sys.stderr = original_stderr

# Thread-safe AI2Thor action execution with targeted logging suppression
def execute_ai2thor_action_safely(controller, action_dict, max_retries=2):
    """Execute AI2Thor action with targeted logging suppression"""
    # Suppress only AI2Thor logging, not all Python logging
    ai2thor_loggers = [
        'ai2thor',
        'ai2thor.controller', 
        'ai2thor.server',
        'ai2thor.platform',
        'ai2thor.util'
    ]
    
    original_levels = {}
    for logger_name in ai2thor_loggers:
        logger = logging.getLogger(logger_name)
        original_levels[logger_name] = logger.level
        logger.setLevel(logging.CRITICAL)
    
    try:
        # Execute the action
        result = controller.step(action_dict)
        return result
        
    except Exception as e:
        # If we get logging errors, try once more with minimal delay
        if "write to closed file" in str(e).lower() and max_retries > 0:
            time.sleep(0.05)  # Very brief delay
            try:
                result = controller.step(action_dict)
                return result
            except:
                pass
        
        # If all else fails, execute normally (let the error propagate)
        raise e
        
    finally:
        # Restore original logging levels
        for logger_name, level in original_levels.items():
            logging.getLogger(logger_name).setLevel(level)

def closest_node(node, nodes, no_robot, clost_node_location):
    crps = []
    distances = distance.cdist([node], nodes)[0]
    dist_indices = np.argsort(np.array(distances))
    for i in range(no_robot):
        # Add bounds checking to prevent IndexError
        max_index = len(dist_indices) - 1
        calculated_index = (i * 5) + clost_node_location[i]
        pos_index = min(calculated_index, max_index)  # Clamp to valid range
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
        


