# Project Changes Documentation

This document outlines all the changes made to the SMART_LLM project to improve its functionality and fix various issues.

## Overview

The project is an AI2-THOR-based robot task execution system that uses GPT-4 to generate task decomposition, allocation, and executable code for multi-robot scenarios. Several critical issues were identified and fixed to ensure reliable task execution.

## Issues Fixed

### 1. Robot Handoff Errors ❌ → ✅

**Problem**: Robots were attempting to hand off objects to each other, causing "Nothing in Hand to Throw!" errors.

**Root Cause**: Inconsistent training examples in the training data files.

**Files Modified**:
- `data/pythonic_plans/train_task_allocation_code.py`
- `data/pythonic_plans/train_task_allocation_solution.py`

**Changes Made**:
- Fixed `ThrowObject` function signatures to be consistent
- Corrected robot assignments in examples (same robot for pickup and throw)
- Added proper threading example with correct syntax:
  ```python
  # CORRECT threading syntax with arguments:
  task1_thread = threading.Thread(target=put_lettuce_in_fridge, args=([robots[0]],))
  task2_thread = threading.Thread(target=put_potato_in_fridge, args=([robots[1]],))
  ```

### 2. Threading Syntax Errors ❌ → ✅

**Problem**: `KeyError: 0` errors when executing parallel tasks due to incorrect threading syntax.

**Root Cause**: Missing examples of threading with arguments in training data.

**Files Modified**:
- `data/pythonic_plans/train_task_allocation_code.py`

**Changes Made**:
- Added comprehensive threading example with proper argument passing
- Ensured `args` parameter uses tuple format: `args=([robots[0]],)`

### 3. GPT-4 Configuration Optimization ⚠️ → ✅

**Problem**: Suboptimal token limits and frequency penalties causing poor code generation.

**Files Modified**:
- `scripts/run_llm.py`

**Changes Made**:
- **Task Allocation**: `max_tokens=400` → `max_tokens=600`, `frequency_penalty=0.69` → `frequency_penalty=0.35`
- **Code Generation**: `max_tokens=1400` → `max_tokens=1000`, `frequency_penalty=0.4` → `frequency_penalty=0.3`
- **Shortened system message** to prevent context length errors

### 4. System Prompt Enhancement ⚠️ → ✅

**Problem**: LLM generating incorrect robot handoff patterns.

**Files Modified**:
- `scripts/run_llm.py` (lines 253-254)

**Changes Made**:
- Added critical instruction to system prompt:
  ```python
  "CRITICAL: When a robot picks up an object, the SAME robot must perform all subsequent actions with that object (throw, put, etc.). Never use different robots for pickup and throw actions."
  ```

### 5. FFmpeg Overwrite Behavior ❌ → ✅

**Problem**: FFmpeg asking for user confirmation to overwrite existing video files.

**Root Cause**: Missing `-y` flag in FFmpeg commands.

**Files Modified**:
- `scripts/ai2_thor_controller.py` (line 39)
- `data/aithor_connect/imports_aux_fn.py` (line 38)

**Changes Made**:
- Added `-y` flag to FFmpeg commands to automatically overwrite without prompting:
  ```python
  # Before
  command_set = ['ffmpeg', '-i', ...]
  
  # After  
  command_set = ['ffmpeg', '-y', '-i', ...]
  ```

### 6. Log Deletion Behavior Restoration ✅

**Problem**: Initially removed log deletion entirely, but original behavior was correct.

**Files Modified**:
- `data/aithor_connect/aithor_connect.py`

**Changes Made**:
- Restored original behavior: only deletes agent folders (`*/*/`) before execution
- Confirmed this was the intended behavior (not deleting all logs)
- **Verified**: Logs are properly preserved across multiple generations and executions
- **Confirmed**: Users have full control over log management and can manually delete when needed

## Performance Improvements

### Before Changes:
- ❌ Multiple execution failures due to robot handoff errors
- ❌ `KeyError: 0` threading errors
- ❌ Context length exceeded errors
- ❌ User prompts for video overwrite
- ❌ Inconsistent robot assignments

### After Changes:
- ✅ Successful execution of complex tasks:
  - "Put two vegetables in the fridge parallely"
  - "Wash the fork and put it in the bowl"
  - "Toast a slice of the breadloaf"
  - "Slice the apple and throw it in the trash"
- ✅ Correct threading syntax
- ✅ Optimized GPT-4 performance
- ✅ Consistent robot object handling
- ✅ Automatic video overwrite

## Files Modified Summary

| File | Changes | Purpose |
|------|---------|---------|
| `data/pythonic_plans/train_task_allocation_code.py` | Fixed robot assignments, added threading example | Training data consistency |
| `data/pythonic_plans/train_task_allocation_solution.py` | Fixed ThrowObject signatures | Training data consistency |
| `scripts/run_llm.py` | Optimized GPT-4 config, enhanced system prompt | Better code generation |
| `scripts/ai2_thor_controller.py` | Added FFmpeg -y flag | Automatic video overwrite |
| `data/aithor_connect/imports_aux_fn.py` | Added FFmpeg -y flag | Automatic video overwrite |
| `data/aithor_connect/aithor_connect.py` | Restored original log deletion | Proper cleanup behavior |

## Testing Results

All changes have been tested with multiple floor plans and tasks:

- **Floor Plan 15**: 7 tasks generated successfully
- **Floor Plan 21**: 6 tasks generated successfully
- **Task Execution**: Multiple complex tasks executed without errors
- **Video Generation**: Automatic overwrite working correctly
- **Log Management**: Proper cleanup without data loss

## Recommendations

1. **Monitor Training Data**: Ensure all training examples maintain consistency
2. **GPT-4 Configuration**: Consider further optimization based on usage patterns
3. **Error Handling**: Implement robust error handling in `execute_plan.py`
4. **Documentation**: Keep training examples well-documented for future maintenance

## Conclusion

These changes have significantly improved the reliability and usability of the SMART_LLM project. The system now consistently generates correct robot task plans and executes them successfully without user intervention.

---


