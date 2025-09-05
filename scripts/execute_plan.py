import os
from pathlib import Path
import subprocess
import argparse

def append_trans_ctr(allocated_plan):
    brk_ctr = 0
    code_segs = allocated_plan.split("\n\n")
    fn_calls = []
    for cd in code_segs:
        if "def" not in cd and "threading.Thread" not in cd and "join" not in cd and cd[-1] == ")":
            # fn_calls.append(cd)
            brk_ctr += 1
    print ("No Breaks: ", brk_ctr)
    return brk_ctr

def compile_aithor_exec_file(expt_name):
    """Compile AI2Thor executable file with improved error handling and performance."""
    import os
    from pathlib import Path
    
    log_path = Path(os.getcwd()) / "logs" / expt_name
    
    # Validate log path exists
    if not log_path.exists():
        raise FileNotFoundError(f"Log directory not found: {log_path}")
    
    executable_plan_parts = []
    
    try:
        # append the imports to the file
        import_file_path = Path(os.getcwd()) / "data" / "aithor_connect" / "imports_aux_fn.py"
        if not import_file_path.exists():
            raise FileNotFoundError(f"Import file not found: {import_file_path}")
        executable_plan_parts.append(import_file_path.read_text())
        
        # append the list of robots and floor plan number
        log_file_path = log_path / "log.txt"
        if not log_file_path.exists():
            raise FileNotFoundError(f"Log file not found: {log_file_path}")
            
        with open(log_file_path, 'r') as log_file:
            log_data = log_file.readlines()
        
        # Validate log data structure
        if len(log_data) < 12:
            raise ValueError("Log file does not contain enough data")
            
        # append the robot list
        executable_plan_parts.append(log_data[8])
        # append the floor number
        flr_no = log_data[4][12:].strip()
        executable_plan_parts.append(f"floor_no = {flr_no}\n\n")
        executable_plan_parts.append(log_data[9])
        trans = log_data[10][8:].strip()
        executable_plan_parts.append(f"no_trans_gt = {trans}")
        max_trans = log_data[11][12:].strip()
        executable_plan_parts.append(f"max_trans = {max_trans}\n")
        
        # append the ai thor connector and helper fns
        connector_file_path = Path(os.getcwd()) / "data" / "aithor_connect" / "aithor_connect.py"
        if not connector_file_path.exists():
            raise FileNotFoundError(f"Connector file not found: {connector_file_path}")
        executable_plan_parts.append(connector_file_path.read_text())
        
        # append the allocated plan
        allocated_plan_path = log_path / "code_plan.py"
        if not allocated_plan_path.exists():
            raise FileNotFoundError(f"Code plan file not found: {allocated_plan_path}")
        allocated_plan = allocated_plan_path.read_text()
        brks = append_trans_ctr(allocated_plan)
        executable_plan_parts.append(allocated_plan)
        executable_plan_parts.append(f"no_trans = {brks}\n")

        # append the task thread termination
        terminate_plan_path = Path(os.getcwd()) / "data" / "aithor_connect" / "end_thread.py"
        if not terminate_plan_path.exists():
            raise FileNotFoundError(f"Terminate plan file not found: {terminate_plan_path}")
        executable_plan_parts.append(terminate_plan_path.read_text())

        # Write the compiled executable plan efficiently
        executable_plan_content = ''.join(executable_plan_parts)
        executable_plan_path = log_path / "executable_plan.py"
        
        with open(executable_plan_path, 'w') as output_file:
            output_file.write(executable_plan_content)
            
        return str(executable_plan_path)
        
    except Exception as e:
        raise RuntimeError(f"Failed to compile executable plan: {str(e)}")

parser = argparse.ArgumentParser()
parser.add_argument("--command", type=str, required=True)
args = parser.parse_args()

expt_name = args.command
print (expt_name)
ai_exec_file = compile_aithor_exec_file(expt_name)

subprocess.run(["python", ai_exec_file])