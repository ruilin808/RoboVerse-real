# Dependency Analysis for eval_real_world.py

**File**: `/home/yore_rong/projects/RoboVerse-real/roboverse_learn_old/roboverse_learn/eval_real_world.py`

**Generated**: 2026-01-05

This document provides a comprehensive recursive analysis of all file dependencies for the real-world evaluation script.

---

## Table of Contents

1. [Overview](#overview)
2. [Dependency Tree](#dependency-tree)
3. [Level 1: Direct Dependencies](#level-1-direct-dependencies)
4. [Level 2-5: Transitive Dependencies](#level-2-5-transitive-dependencies)
5. [External Packages](#external-packages)
6. [Missing Files](#missing-files)
7. [Summary](#summary)

---

## Overview

The `eval_real_world.py` script is the entry point for evaluating trained policies in real-world robotic environments. It orchestrates:
- Real-world robot control via ROS
- Policy inference using trained checkpoints
- Camera and sensor data acquisition
- Domain randomization configurations
- Simulation environment setup (for interface compatibility)

---

## Dependency Tree

```
eval_real_world.py
├── LEVEL 1: Direct Local Imports
│   ├── roboverse_learn.algorithms.utils.real_world_env_ros [MISSING]
│   ├── roboverse_learn.algorithms
│   ├── roboverse_learn.algorithms.utils.train_data_selector [MISSING]
│   ├── roboverse_learn.algorithms.utils.pnt_cloud_getter [MISSING, CONDITIONAL]
│   ├── metasim.cfg.randomization
│   ├── metasim.cfg.scenario
│   ├── metasim.cfg.sensors.cameras
│   ├── metasim.constants
│   ├── metasim.utils.demo_util
│   └── metasim.utils.setup_util
│
├── LEVEL 2: roboverse_learn Transitive Dependencies
│   ├── algorithms.__init__.py
│   │   ├── base_runner.py
│   │   ├── dp_runner.py
│   │   ├── act_runner.py [CONDITIONAL]
│   │   ├── mlp_runner.py [CONDITIONAL]
│   │   └── vla_runner.py [CONDITIONAL]
│   │
│   ├── base_runner.py dependencies
│   │   ├── metasim.cfg.policy.base_policy
│   │   ├── metasim.cfg.scenario
│   │   ├── metasim.utils.kinematics_utils
│   │   ├── curobo.types.math [EXTERNAL]
│   │   ├── pytorch3d.transforms [EXTERNAL]
│   │   └── diffusion_policy.common.pytorch_util [EXTERNAL]
│   │
│   └── dp_runner.py dependencies
│       ├── metasim.cfg.policy
│       ├── metasim.types
│       ├── algorithms.utils.transformpcd [MISSING, CONDITIONAL]
│       ├── algorithms.diffusion_policy.*.robot_spUnet_dataset [MISSING, CONDITIONAL]
│       ├── algorithms.diffusion_policy.*.robot_pointcloud_dataset [MISSING, CONDITIONAL]
│       ├── diffusion_policy [EXTERNAL]
│       ├── hydra.utils [EXTERNAL]
│       └── omegaconf [EXTERNAL]
│
├── LEVEL 3-5: Metasim Transitive Dependencies
│   ├── metasim_old/cfg/ (Legacy configuration)
│   │   ├── scenario.py
│   │   ├── randomization.py
│   │   ├── sensors/cameras.py
│   │   ├── policy/base_policy.py
│   │   ├── checkers/
│   │   ├── control.py
│   │   ├── lights.py
│   │   ├── objects.py
│   │   ├── render.py
│   │   ├── robots/base_robot_cfg.py
│   │   ├── scenes/base_scene_cfg.py
│   │   ├── sensors/
│   │   ├── simulator_params.py
│   │   └── tasks/base_task_cfg.py
│   │
│   ├── metasim/scenario/ (Current structure)
│   │   ├── scenario.py
│   │   ├── cameras.py
│   │   ├── lights.py
│   │   ├── objects.py
│   │   ├── render.py
│   │   ├── robot.py
│   │   ├── grounds.py
│   │   ├── scene.py
│   │   └── simulator_params.py
│   │
│   ├── metasim/utils/
│   │   ├── setup_util.py
│   │   ├── demo_util/
│   │   │   ├── __init__.py
│   │   │   ├── demo_util.py
│   │   │   ├── demo_util_v2.py
│   │   │   ├── demo_util_v3.py
│   │   │   └── loader.py
│   │   ├── kinematics_utils.py
│   │   ├── configclass.py
│   │   ├── string_util.py
│   │   ├── hf_util.py
│   │   └── math.py
│   │
│   ├── metasim/sim/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── hybrid.py
│   │   └── parallel.py
│   │
│   └── metasim/constants.py
│
└── EXTERNAL PACKAGES
    ├── Deep Learning: torch, pytorch3d
    ├── Robotics: curobo, isaacgym
    ├── ML Frameworks: diffusion_policy, hydra, omegaconf
    ├── Computer Vision: opencv-python, imageio, Pillow
    ├── Utilities: tyro, loguru, rich, tqdm, termcolor, rootutils
    └── Standard Library: datetime, random, os, sys, time, select, typing
```

---

## Level 1: Direct Dependencies

### Local Project Files (roboverse_learn_old)

#### 1. **roboverse_learn.algorithms.utils.real_world_env_ros** ❌ MISSING
- **Expected Path**: `roboverse_learn_old/roboverse_learn/algorithms/utils/real_world_env_ros.py`
- **Provides**: `RealWorldEnv` class
- **Purpose**: Interface to real-world robot via ROS
- **Status**: **CRITICAL** - Required for script execution

#### 2. **roboverse_learn.algorithms**
- **Path**: `roboverse_learn_old/roboverse_learn/algorithms/__init__.py`
- **Imports Used**:
  - `PolicyRunner` - Base class for policy execution
  - `get_runner()` - Factory function to get algorithm-specific runner
- **Status**: ✅ Found

#### 3. **roboverse_learn.algorithms.utils.train_data_selector** ❌ MISSING
- **Expected Path**: `roboverse_learn_old/roboverse_learn/algorithms/utils/train_data_selector.py`
- **Provides**: `reorder_init_states()` function
- **Purpose**: Reorder initial states for training data
- **Status**: **CRITICAL** - Required for script execution

#### 4. **roboverse_learn.algorithms.utils.pnt_cloud_getter** ❌ MISSING (Conditional)
- **Expected Path**: `roboverse_learn_old/roboverse_learn/algorithms/utils/pnt_cloud_getter.py`
- **Provides**: `PntCloudGetter` class
- **Purpose**: Generate point clouds from depth images
- **Condition**: Only imported when using point cloud observations and NOT using RealSense point clouds directly
- **Status**: CONDITIONAL - Required only for specific configurations

### Metasim Files

#### 5. **metasim.cfg.randomization**
- **Path**: `metasim_old/cfg/randomization.py`
- **Imports Used**: `RandomizationCfg`
- **Purpose**: Domain randomization configuration
- **Status**: ✅ Found

#### 6. **metasim.cfg.scenario**
- **Path**: `metasim_old/cfg/scenario.py`
- **Imports Used**: `ScenarioCfg`
- **Purpose**: Overall scenario configuration
- **Status**: ✅ Found

#### 7. **metasim.cfg.sensors.cameras**
- **Path**: `metasim_old/cfg/sensors/cameras.py`
- **Imports Used**: `PinholeCameraCfg`
- **Purpose**: Camera configuration (used for interface compatibility only)
- **Status**: ✅ Found

#### 8. **metasim.constants**
- **Path**: `metasim/constants.py`
- **Imports Used**: `SimType`
- **Purpose**: Simulator type enumeration
- **Status**: ✅ Found

#### 9. **metasim.utils.demo_util**
- **Path**: `metasim/utils/demo_util/__init__.py`
- **Imports Used**: `get_traj()`
- **Purpose**: Load trajectory data
- **Status**: ✅ Found

#### 10. **metasim.utils.setup_util**
- **Path**: `metasim/utils/setup_util.py`
- **Imports Used**:
  - `get_robot()` - Get robot configuration
  - `get_sim_env_class()` - Get simulator environment class
  - `get_task()` - Get task configuration
  - `get_wrapper_class()` - Get environment wrapper class
- **Purpose**: Utility functions for setting up simulation components
- **Status**: ✅ Found

---

## Level 2-5: Transitive Dependencies

### From roboverse_learn.algorithms (Level 2)

#### 11. **base_runner.py**
- **Path**: `roboverse_learn_old/roboverse_learn/algorithms/base_runner.py`
- **Purpose**: Base class for all policy runners
- **Key Methods**:
  - `process_obs()` - Process observations before policy inference
  - `get_action()` - Get action from policy
  - `predict_action()` - Policy forward pass
  - `_solve_ik()` - Inverse kinematics solving
  - `process_action()` - Process actions before execution
- **Dependencies**:
  - `metasim.cfg.policy.base_policy` - Policy configuration
  - `metasim.utils.kinematics_utils` - IK solving with cuRobo
  - `curobo.types.math` - Pose types
  - `pytorch3d.transforms` - 3D transformations
  - `diffusion_policy.common.pytorch_util` - PyTorch utilities

#### 12. **dp_runner.py**
- **Path**: `roboverse_learn_old/roboverse_learn/algorithms/dp_runner.py`
- **Purpose**: Runner for Diffusion Policy algorithm
- **Dependencies**:
  - `metasim.cfg.policy` - Diffusion Policy configuration
  - `hydra.utils` - Hydra configuration utilities
  - `omegaconf` - OmegaConf configuration
  - `diffusion_policy` - Diffusion Policy package
  - Various dataset modules [MISSING]

#### 13. **act_runner.py** (Conditional)
- **Path**: `roboverse_learn_old/roboverse_learn/algorithms/act_runner.py`
- **Purpose**: Runner for ACT (Action Chunking Transformer) algorithm
- **Condition**: Loaded when `args.algo == "act"`

#### 14. **mlp_runner.py** (Conditional)
- **Path**: `roboverse_learn_old/roboverse_learn/algorithms/mlp_runner.py`
- **Purpose**: Runner for MLP baseline
- **Condition**: Loaded when `args.algo == "mlp"`

#### 15. **vla_runner.py** (Conditional)
- **Path**: `roboverse_learn_old/roboverse_learn/algorithms/vla_runner.py`
- **Purpose**: Runner for Vision-Language-Action models (OpenVLA, Octo)
- **Condition**: Loaded when `args.algo` is a VLA variant

### From metasim_old/cfg/ (Level 3-4)

#### Configuration Components

16. **metasim.cfg.policy.base_policy**
    - **Path**: `metasim_old/cfg/policy/base_policy.py`
    - **Provides**: `BasePolicyCfg`, `ObsCfg`, `ActionCfg`, `EndEffectorCfg`

17. **metasim.cfg.checkers**
    - **Provides**: `BaseChecker`, `EmptyChecker`
    - **Purpose**: Success/failure detection

18. **metasim.cfg.control**
    - **Provides**: `ControlCfg`
    - **Purpose**: Robot control configuration

19. **metasim.cfg.lights**
    - **Provides**: `BaseLightCfg`, `CylinderLightCfg`, `DistantLightCfg`
    - **Purpose**: Scene lighting configuration

20. **metasim.cfg.objects**
    - **Provides**: `BaseObjCfg`
    - **Purpose**: Object configuration

21. **metasim.cfg.render**
    - **Provides**: `RenderCfg`
    - **Purpose**: Rendering configuration

22. **metasim.cfg.robots.base_robot_cfg**
    - **Provides**: `BaseRobotCfg`
    - **Purpose**: Robot configuration

23. **metasim.cfg.scenes.base_scene_cfg**
    - **Provides**: `SceneCfg`
    - **Purpose**: Scene configuration

24. **metasim.cfg.sensors**
    - **Provides**: `BaseCameraCfg`, `BaseSensorCfg`
    - **Purpose**: Sensor configuration

25. **metasim.cfg.simulator_params**
    - **Provides**: `SimParamCfg`
    - **Purpose**: Simulator parameters

26. **metasim.cfg.tasks.base_task_cfg**
    - **Provides**: `BaseTaskCfg`
    - **Purpose**: Task configuration

### From metasim/ (Current version, Level 3-5)

#### Scenario Components

27. **metasim.scenario.scenario.py**
    - **Path**: `metasim/scenario/scenario.py`
    - **Purpose**: Main scenario configuration class

28. **metasim.scenario.cameras.py**
    - **Provides**: `BaseCameraCfg`, `PinholeCameraCfg`

29. **metasim.scenario.lights.py**
    - **Provides**: `BaseLightCfg`, `DistantLightCfg`, `CylinderLightCfg`

30. **metasim.scenario.objects.py**
    - **Provides**: `BaseObjCfg`, `RigidObjCfg`, `ArticulationObjCfg`

31. **metasim.scenario.render.py**
    - **Provides**: `RenderCfg`

32. **metasim.scenario.robot.py**
    - **Provides**: `RobotCfg`

33. **metasim.scenario.grounds.py**
    - **Provides**: `GroundCfg`

34. **metasim.scenario.scene.py**
    - **Provides**: `SceneCfg`, `GSSceneCfg`

#### Simulation Components

35. **metasim.sim.base.py**
    - **Path**: `metasim/sim/base.py`
    - **Provides**: `BaseSimHandler`
    - **Purpose**: Base simulation handler

36. **metasim.sim.hybrid.py**
    - **Provides**: `HybridSimHandler`
    - **Purpose**: Hybrid simulation (physics + rendering)

37. **metasim.sim.parallel.py**
    - **Provides**: `ParallelSimWrapper`
    - **Purpose**: Parallel environment execution

#### Utility Components

38. **metasim.utils.setup_util.py**
    - **Path**: `metasim/utils/setup_util.py`
    - **Functions**: `get_robot()`, `get_task()`, `get_sim_env_class()`, `get_wrapper_class()`

39. **metasim.utils.demo_util/**
    - `demo_util.py` - `get_traj()` implementation
    - `demo_util_v2.py` - `get_traj_v2()`
    - `demo_util_v3.py` - `convert_traj_v2_to_v3()`
    - `loader.py` - `load_traj_file()`, `save_traj_file()`

40. **metasim.utils.kinematics_utils.py**
    - **Path**: `metasim_old/utils/kinematics_utils.py`
    - **Functions**: `get_curobo_models()`
    - **Dependencies**: cuRobo library

41. **metasim.utils.configclass.py**
    - **Provides**: `@configclass` decorator

42. **metasim.utils.string_util.py**
    - **Provides**: String manipulation utilities

43. **metasim.utils.hf_util.py**
    - **Provides**: `FileDownloader` for HuggingFace models/assets

44. **metasim.utils.math.py**
    - **Provides**: Math utilities (`matrix_from_quat()`, `quat_from_euler_xyz()`)

45. **metasim.utils.__init__.py**
    - **Provides**: `is_camel_case()`, `is_snake_case()`, `to_camel_case()`

---

## External Packages

### Deep Learning & Scientific Computing

- **`torch`** - PyTorch deep learning framework
  - Used for: Neural network inference, tensor operations
  - Version required: Compatible with trained model checkpoints

- **`torch.nn.functional`** - PyTorch functional API
  - Used for: Image resizing, interpolation

- **`numpy`** - Numerical computing
  - Used for: Array operations, image processing

- **`pytorch3d.transforms`** - 3D transformations
  - Used for: Rotation matrices, quaternion operations

### Computer Vision

- **`cv2`** (OpenCV) - Computer vision library
  - Used for: Image processing, depth inpainting, GUI for crop adjustment
  - Required modules: `cv2.inpaint()`, `cv2.ximgproc.guidedFilter()` (requires opencv-contrib-python)

- **`imageio.v2`** - Image I/O
  - Used for: Saving video outputs, reading/writing images

- **`PIL`** (Pillow) - Python Imaging Library
  - Used for: Image format conversions

### Robotics

- **`isaacgym`** (Optional)
  - Used for: NVIDIA Isaac Gym simulator integration
  - Status: Optional import, script continues if not available

- **`curobo`** - NVIDIA cuRobo kinematics library
  - Modules used:
    - `curobo.cuda_robot_model.cuda_robot_model` - GPU-accelerated forward kinematics
    - `curobo.wrap.reacher.ik_solver` - Inverse kinematics solver
    - `curobo.geom.types` - Geometry types (Cuboid, WorldConfig)
    - `curobo.types.base` - Base types (TensorDeviceType)
    - `curobo.types.robot` - Robot configuration
    - `curobo.types.math` - Math types (Pose)
    - `curobo.util_file` - File utilities
  - Used for: Real-time IK/FK solving for end-effector control

### Machine Learning Frameworks

- **`diffusion_policy`** - Diffusion Policy implementation
  - Modules used:
    - `diffusion_policy.common.pytorch_util` - PyTorch utilities
    - `diffusion_policy.RobotWorkspace` - Robot workspace definition
  - Used for: Diffusion Policy algorithm implementation

- **`hydra`** - Hydra configuration framework
  - Module: `hydra.utils`
  - Used for: Dynamic configuration management

- **`omegaconf`** - OmegaConf configuration
  - Used for: Configuration object manipulation

### Configuration & CLI

- **`tyro`** - CLI argument parser
  - Used for: Type-safe command-line interface from dataclasses

- **`dataclasses`** - Python dataclasses
  - Used for: Structured configuration (Args class)

### Logging & Display

- **`loguru`** - Logging library
  - Used for: Structured logging with `logger` instance

- **`rich.logging`** - Rich console output
  - Module: `RichHandler`
  - Used for: Beautiful terminal logging

- **`tqdm`** - Progress bars
  - Used for: Progress visualization during evaluation

- **`termcolor`** - Terminal colors
  - Function: `cprint()`
  - Used for: Colored terminal output

### Utilities

- **`rootutils`** - Project root utilities
  - Used for: Setting up Python path relative to project root

- **`gymnasium`** (gym) - OpenAI Gym environment interface
  - Used for: Environment interface compatibility

### Standard Library

- **`datetime`** - Date/time handling
  - Used for: Timestamp generation for output files

- **`random`** - Random number generation
  - Used for: Randomization

- **`os`, `sys`** - System utilities
  - Used for: File operations, path manipulation, stdin reading

- **`time`** - Time utilities
  - Used for: Timing measurements, sleep

- **`select`** - I/O multiplexing
  - Used for: Non-blocking stdin reading for success signal

- **`typing`** - Type hints
  - Used for: Type annotations (Literal, Optional, Union)

- **`collections`** - Collection types
  - Used for: Deque and other data structures

- **`importlib`** - Dynamic imports
  - Used for: Runtime module loading

- **`dill`** - Enhanced pickling
  - Used for: Serialization

- **`math`** - Mathematical functions
  - Used for: Math operations

- **`enum`** - Enumerations
  - Used for: Enum types

---

## Missing Files

### Critical Missing Files (Required)

These files are essential for `eval_real_world.py` to execute:

1. **`roboverse_learn_old/roboverse_learn/algorithms/utils/real_world_env_ros.py`**
   - **Provides**: `RealWorldEnv` class
   - **Purpose**: Interface to real-world robot hardware via ROS
   - **Impact**: Script will fail immediately on import
   - **Required for**: All real-world evaluation

2. **`roboverse_learn_old/roboverse_learn/algorithms/utils/train_data_selector.py`**
   - **Provides**: `reorder_init_states()` function
   - **Purpose**: Reorder initial states for data selection
   - **Impact**: Script will fail on import
   - **Required for**: Data preprocessing

### Conditional Missing Files

These files are required only under specific configurations:

3. **`roboverse_learn_old/roboverse_learn/algorithms/utils/pnt_cloud_getter.py`**
   - **Provides**: `PntCloudGetter` class
   - **Purpose**: Generate point clouds from RGB-D images
   - **Condition**: Required when:
     - Policy uses point cloud observations (`use_pcd(cfg) == True`)
     - NOT using RealSense point cloud directly (`args.use_rs_pntcloud == False`)
   - **Impact**: Script will fail at runtime if conditions are met

4. **`roboverse_learn_old/roboverse_learn/algorithms/utils/transformpcd.py`**
   - **Provides**: `ComposePCD` class
   - **Purpose**: Point cloud transformations
   - **Condition**: Required by `dp_runner.py` for point cloud processing
   - **Impact**: Diffusion Policy runner will fail for point cloud tasks

5. **`roboverse_learn_old/roboverse_learn/algorithms/diffusion_policy/diffusion_policy/dataset/robot_spUnet_dataset.py`**
   - **Provides**: `point_collate_fn()` function
   - **Purpose**: Batch collation for sparse UNet point cloud data
   - **Condition**: Required when using Sparse UNet for point cloud encoding
   - **Impact**: Training/evaluation will fail for spUnet configurations

6. **`roboverse_learn_old/roboverse_learn/algorithms/diffusion_policy/diffusion_policy/dataset/robot_pointcloud_dataset.py`**
   - **Provides**: `ROBOT_ROOT_STATES`, `transform_point_cloud()` functions
   - **Purpose**: Point cloud dataset handling and transformations
   - **Condition**: Required for point cloud-based policies
   - **Impact**: Dataset loading will fail for point cloud policies

### Why These Files Might Be Missing

Possible reasons for missing files:

1. **Incomplete Repository Clone**: Some files may not have been committed to version control
2. **Private/Proprietary Code**: Real-world robot interface may be kept private for security
3. **Hardware-Specific**: `real_world_env_ros.py` likely contains hardware-specific configuration
4. **In Development**: Some utilities may still be under development
5. **Alternative Location**: Files might exist under different names or paths

### Recommendations

To make the script functional:

1. **For RealWorldEnv**:
   - Create or locate the real-world robot interface implementation
   - Ensure ROS dependencies are installed and configured
   - May need custom implementation based on specific robot hardware

2. **For train_data_selector**:
   - Implement `reorder_init_states()` function or remove the import if unused
   - Check if this function is actually called in the script

3. **For Point Cloud Files**:
   - Only needed if using point cloud observations
   - Can skip if using RGB-only policies
   - May need to implement custom point cloud processing pipeline

---

## Summary

### Dependency Statistics

- **Total Local Files (Found)**: ~50 files
- **Total Local Files (Missing)**: 6 files (2 critical, 4 conditional)
- **External Packages**: 20+ packages
- **Metasim Files Used**: ~40 files across old and new versions
- **Dependency Levels**: 5+ levels deep

### Key Observations

1. **Dual Metasim Versions**: The project uses both legacy (`metasim_old/`) and current (`metasim/`) versions of the metasim framework, indicating ongoing migration.

2. **Heavy External Dependencies**: Reliance on specialized robotics libraries (cuRobo, Isaac Gym), deep learning frameworks (PyTorch, Diffusion Policy), and computer vision tools (OpenCV).

3. **Modular Architecture**: Clear separation between:
   - Policy runners (algorithm-specific)
   - Environment interfaces (simulation vs real-world)
   - Configuration management (Hydra/OmegaConf)
   - Utility functions (kinematics, visualization, data loading)

4. **Conditional Execution Paths**: Many imports and code paths are conditional based on:
   - Algorithm type (`args.algo`)
   - Observation modality (RGB, RGBD, point cloud, sensors)
   - Control mode (joint control vs end-effector control)
   - Data source (RealSense vs computed point clouds)

5. **Missing Critical Components**: The script cannot execute without implementing/locating the real-world robot interface (`RealWorldEnv`).

### Dependency Graph Complexity

The dependency graph spans:
- **5+ levels** of transitive dependencies
- **Multiple packages** (roboverse_learn_old, metasim, metasim_old)
- **20+ external libraries**
- **Mix of local and installed packages**

This complexity reflects a comprehensive robotic learning system with simulation, real-world deployment, and multiple algorithm implementations.

---

*Analysis completed: 2026-01-05*
