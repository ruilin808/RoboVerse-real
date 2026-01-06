# File Comparison Report

This report lists files with matching names in corresponding folder pairs.

## Summary

### metasim vs metasim_old
- **Total files in metasim**: 165
- **Total files in metasim_old**: 739
- **Files with identical paths**: 52
- **Unique filenames appearing in both**: 49

### roboverse_learn vs roboverse_learn_old
- **Total files in roboverse_learn**: 192
- **Total files in roboverse_learn_old**: 99
- **Files with identical paths**: 0
- **Unique filenames appearing in both**: 39

---

## metasim vs metasim_old

### Files with Identical Relative Paths (52 files)

- `__init__.py`
- `constants.py`
- `sim/__init__.py`
- `sim/base.py`
- `sim/blender/__init__.py`
- `sim/blender/blender.py`
- `sim/blender/utils/__init__.py`
- `sim/blender/utils/camera_util.py`
- `sim/blender/utils/common_util.py`
- `sim/genesis/__init__.py`
- `sim/genesis/genesis.py`
- `sim/hybrid.py`
- `sim/isaacgym/__init__.py`
- `sim/isaacgym/isaacgym.py`
- `sim/mjx/__init__.py`
- `sim/mjx/mjx.py`
- `sim/mjx/mjx_helper.py`
- `sim/mujoco/__init__.py`
- `sim/mujoco/mujoco.py`
- `sim/parallel.py`
- `sim/pybullet/__init__.py`
- `sim/pybullet/pybullet.py`
- `sim/pyrep/__init__.py`
- `sim/pyrep/pyrep.py`
- `sim/sapien/__init__.py`
- `sim/sapien/sapien2.py`
- `sim/sapien/sapien3.py`
- `types.py`
- `utils/__init__.py`
- `utils/camera_util.py`
- `utils/color_util.py`
- `utils/configclass.py`
- `utils/demo_util/__init__.py`
- `utils/demo_util/demo_util.py`
- `utils/demo_util/demo_util_v2.py`
- `utils/demo_util/demo_util_v3.py`
- `utils/demo_util/loader.py`
- `utils/dict.py`
- `utils/hf_util.py`
- `utils/humanoid_reward_util.py`
- `utils/humanoid_robot_util.py`
- `utils/io_util.py`
- `utils/math.py`
- `utils/parse_util.py`
- `utils/save_util/__init__.py`
- `utils/save_util/save_util.py`
- `utils/setup_util.py`
- `utils/state.py`
- `utils/string_util.py`
- `utils/teleop_utils.py`
- `utils/tensor_util.py`
- `utils/viz_utils.py`

### Files with Same Basename but Different Paths

- **`README.md`**
  - metasim: `utils/viser/README.md`, `utils/rerun/README.md`
  - metasim_old: `data/quick_start/materials/README.md`
- **`__init__.py`**
  - metasim: `sim/blender/__init__.py`, `randomization/core/__init__.py`, `example/example_pack/robots/__init__.py`, `utils/save_util/__init__.py`, `example/example_pack/tasks/checkers/__init__.py`, `sim/__init__.py`, `sim/isaacgym/__init__.py`, `task/__init__.py`, `example/example_pack/tasks/__init__.py`, `utils/rerun/__init__.py`, `sim/isaacsim/__init__.py`, `randomization/__init__.py`, `test/__init__.py`, `test/test_scenario_cfg/__init__.py`, `scenario/__init__.py`, `queries/__init__.py`, `utils/demo_util/__init__.py`, `utils/__init__.py`, `test/sim/__init__.py`, `__init__.py`, `test/randomization/__init__.py`, `sim/pybullet/__init__.py`, `sim/blender/utils/__init__.py`, `test/queries/__init__.py`, `sim/genesis/__init__.py`, `sim/mjx/__init__.py`, `example/__init__.py`, `randomization/presets/__init__.py`, `sim/mujoco/__init__.py`, `test/utils/__init__.py`, `sim/sapien/__init__.py`, `test/test_scenario_cfg/test_robot_cfg/__init__.py`, `sim/pyrep/__init__.py`
  - metasim_old: `cfg/tasks/open6dor/task/Pos/__init__.py`, `sim/blender/__init__.py`, `cfg/tasks/libero/libero_90/__init__.py`, `cfg/tasks/gapartnet/__init__.py`, `sim/blender/utils/__init__.py`, `cfg/tasks/open6dor/task/PosRot/__init__.py`, `sim/sapien/__init__.py`, `cfg/tasks/open6dor/task/__init__.py`, `cfg/tasks/humanoidbench/__init__.py`, `cfg/tasks/debug/__init__.py`, `cfg/tasks/isaacgym_envs/__init__.py`, `cfg/tasks/graspnet/__init__.py`, `utils/demo_util/__init__.py`, `utils/__init__.py`, `cfg/tasks/gpt/__init__.py`, `sim/genesis/__init__.py`, `cfg/tasks/rlafford/__init__.py`, `cfg/tasks/uh1/__init__.py`, `cfg/tasks/__init__.py`, `cfg/tasks/libero/__init__.py`, `cfg/tasks/open6dor/utils/__init__.py`, `sim/isaacgym/__init__.py`, `cfg/tasks/skillblender/__init__.py`, `cfg/policy/__init__.py`, `cfg/scenes/__init__.py`, `__init__.py`, `sim/pybullet/__init__.py`, `cfg/tasks/metaworld/__init__.py`, `cfg/tasks/libero/libero_objects/__init__.py`, `cfg/tasks/rlbench/__init__.py`, `cfg/sensors/__init__.py`, `cfg/tasks/gapartmanip/__init__.py`, `cfg/tasks/dmcontrol/__init__.py`, `cfg/__init__.py`, `cfg/tasks/calvin/__init__.py`, `utils/save_util/__init__.py`, `sim/__init__.py`, `cfg/tasks/maniskill/utils/__init__.py`, `cfg/tasks/maniskill/__init__.py`, `cfg/checkers/__init__.py`, `sim/isaaclab/__init__.py`, `cfg/tasks/open6dor/task/Rot/__init__.py`, `cfg/tasks/open6dor/__init__.py`, `cfg/robots/__init__.py`, `sim/mjx/__init__.py`, `cfg/tasks/arnold/__init__.py`, `scripts/__init__.py`, `sim/mujoco/__init__.py`, `cfg/tasks/simpler_env/__init__.py`, `cfg/tasks/fetch/__init__.py`, `cfg/tasks/robosuite/__init__.py`, `sim/pyrep/__init__.py`
- **`base.py`**
  - metasim: `task/base.py`, `sim/base.py`, `queries/base.py`, `randomization/base.py`
  - metasim_old: `sim/base.py`
- **`camera_util.py`**
  - metasim: `utils/camera_util.py`, `sim/blender/utils/camera_util.py`
  - metasim_old: `utils/camera_util.py`, `sim/blender/utils/camera_util.py`
- **`cameras.py`**
  - metasim: `scenario/cameras.py`
  - metasim_old: `cfg/sensors/cameras.py`
- **`checkers.py`**
  - metasim: `example/example_pack/tasks/checkers/checkers.py`
  - metasim_old: `cfg/checkers/checkers.py`
- **`detectors.py`**
  - metasim: `example/example_pack/tasks/checkers/detectors.py`
  - metasim_old: `cfg/checkers/detectors.py`
- **`franka_cfg.py`**
  - metasim: `example/example_pack/robots/franka_cfg.py`
  - metasim_old: `cfg/robots/franka_cfg.py`
- **`h1_cfg.py`**
  - metasim: `example/example_pack/robots/h1_cfg.py`
  - metasim_old: `cfg/robots/h1_cfg.py`
- **`lights.py`**
  - metasim: `scenario/lights.py`
  - metasim_old: `cfg/lights.py`
- **`objects.py`**
  - metasim: `scenario/objects.py`
  - metasim_old: `cfg/objects.py`
- **`render.py`**
  - metasim: `scenario/render.py`
  - metasim_old: `cfg/render.py`
- **`scenario.py`**
  - metasim: `scenario/scenario.py`
  - metasim_old: `cfg/scenario.py`
- **`simulator_params.py`**
  - metasim: `scenario/simulator_params.py`
  - metasim_old: `cfg/simulator_params.py`

---

## roboverse_learn vs roboverse_learn_old

### Files with Identical Relative Paths (0 files)

*No files with identical paths found.*

### Files with Same Basename but Different Paths

- **`.gitignore`**
  - roboverse_learn: `vla/OpenVLA/.gitignore`, `vla/rlds_utils/.gitignore`, `vla/SmolVLA/.gitignore`, `il/policies/dp/.gitignore`, `.gitignore`
  - roboverse_learn_old: `roboverse_learn/algorithms/.gitignore`, `roboverse_learn/algorithms/act/diffusion_policy/.gitignore`, `roboverse_learn/.gitignore`
- **`LICENSE`**
  - roboverse_learn: `il/policies/act/detr/LICENSE`, `vla/rlds_utils/LICENSE`, `il/policies/dp/models/bet/libraries/mingpt/LICENSE`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/detr/LICENSE`
- **`README.md`**
  - roboverse_learn: `il/policies/act/detr/README.md`, `il/README.md`, `vla/README.md`, `vla/pi0/README.md`, `vla/rlds_utils/README.md`, `rl/fast_td3/README.md`, `vla/OpenVLA/README.md`, `il/policies/vita/README.md`, `il/policies/act/README.md`, `il/policies/fm/README.md`, `rl/clean_rl/README.md`, `vla/rlds_utils/roboverse/README.md`, `vla/SmolVLA/README.md`, `rl/rsl_rl/README.md`, `il/policies/dp/README.md`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/README.md`, `roboverse_learn/algorithms/act/detr/README.md`, `roboverse_learn/README.md`
- **`__init__.py`**
  - roboverse_learn: `il/policies/act/detr/util/__init__.py`, `il/runners/__init__.py`, `il/policies/dp/__init__.py`, `il/__init__.py`, `il/datasets/__init__.py`, `il/configs/__init__.py`, `vla/rlds_utils/roboverse/__init__.py`, `il/policies/dp/models/bet/libraries/mingpt/__init__.py`, `il/utils/flow/__init__.py`, `il/policies/dp/models/bet/action_ae/__init__.py`, `rl/configs/__init__.py`, `rl/configs/clean_rl/__init__.py`, `il/policies/act/detr/models/__init__.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/detr/util/__init__.py`, `roboverse_learn/algorithms/act/diffusion_policy/diffusion_policy/__init__.py`, `roboverse_learn/algorithms/__init__.py`, `roboverse_learn/algorithms/act/detr/models/__init__.py`
- **`backbone.py`**
  - roboverse_learn: `il/policies/act/detr/models/backbone.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/detr/models/backbone.py`
- **`base_runner.py`**
  - roboverse_learn: `il/runners/base_runner.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/base_runner.py`
- **`box_ops.py`**
  - roboverse_learn: `il/policies/act/detr/util/box_ops.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/detr/util/box_ops.py`
- **`checkpoint_util.py`**
  - roboverse_learn: `il/utils/checkpoint_util.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/diffusion_policy/diffusion_policy/common/checkpoint_util.py`
- **`conda_env.yaml`**
  - roboverse_learn: `il/policies/act/conda_env.yaml`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/conda_env.yaml`
- **`constants.py`**
  - roboverse_learn: `il/policies/act/constants.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/constants.py`
- **`cv2_util.py`**
  - roboverse_learn: `il/utils/cv2_util.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/diffusion_policy/diffusion_policy/common/cv2_util.py`
- **`data2zarr_dp.py`**
  - roboverse_learn: `il/data2zarr_dp.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/data2zarr_dp.py`
- **`detr_vae.py`**
  - roboverse_learn: `il/policies/act/detr/models/detr_vae.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/detr/models/detr_vae.py`
- **`env_util.py`**
  - roboverse_learn: `il/utils/env_util.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/diffusion_policy/diffusion_policy/common/env_util.py`
- **`eval.py`**
  - roboverse_learn: `rl/rsl_rl/eval.py`
  - roboverse_learn_old: `roboverse_learn/eval.py`
- **`imitate_episodes.py`**
  - roboverse_learn: `il/policies/act/imitate_episodes.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/imitate_episodes.py`
- **`json_logger.py`**
  - roboverse_learn: `il/utils/json_logger.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/diffusion_policy/diffusion_policy/common/json_logger.py`
- **`main.py`**
  - roboverse_learn: `il/policies/act/detr/main.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/detr/main.py`
- **`misc.py`**
  - roboverse_learn: `il/policies/act/detr/util/misc.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/detr/util/misc.py`
- **`nested_dict_util.py`**
  - roboverse_learn: `il/utils/nested_dict_util.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/diffusion_policy/diffusion_policy/common/nested_dict_util.py`
- **`normalize_util.py`**
  - roboverse_learn: `il/utils/normalize_util.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/diffusion_policy/diffusion_policy/common/normalize_util.py`
- **`plot_utils.py`**
  - roboverse_learn: `il/policies/act/detr/util/plot_utils.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/detr/util/plot_utils.py`
- **`policy.py`**
  - roboverse_learn: `il/policies/act/policy.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/policy.py`
- **`pose_trajectory_interpolator.py`**
  - roboverse_learn: `il/utils/pose_trajectory_interpolator.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/diffusion_policy/diffusion_policy/common/pose_trajectory_interpolator.py`
- **`position_encoding.py`**
  - roboverse_learn: `il/policies/act/detr/models/position_encoding.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/detr/models/position_encoding.py`
- **`precise_sleep.py`**
  - roboverse_learn: `il/utils/precise_sleep.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/diffusion_policy/diffusion_policy/common/precise_sleep.py`
- **`pymunk_override.py`**
  - roboverse_learn: `il/utils/pymunk_override.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/diffusion_policy/diffusion_policy/common/pymunk_override.py`
- **`pymunk_util.py`**
  - roboverse_learn: `il/utils/pymunk_util.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/diffusion_policy/diffusion_policy/common/pymunk_util.py`
- **`pytorch_util.py`**
  - roboverse_learn: `il/utils/pytorch_util.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/diffusion_policy/diffusion_policy/common/pytorch_util.py`
- **`replay_buffer.py`**
  - roboverse_learn: `il/utils/replay_buffer.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/diffusion_policy/diffusion_policy/common/replay_buffer.py`
- **`robomimic_config_util.py`**
  - roboverse_learn: `il/utils/robomimic_config_util.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/diffusion_policy/diffusion_policy/common/robomimic_config_util.py`
- **`robomimic_util.py`**
  - roboverse_learn: `il/utils/robomimic_util.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/diffusion_policy/diffusion_policy/common/robomimic_util.py`
- **`sampler.py`**
  - roboverse_learn: `il/utils/sampler.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/diffusion_policy/diffusion_policy/common/sampler.py`
- **`scripted_policy.py`**
  - roboverse_learn: `il/policies/act/scripted_policy.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/scripted_policy.py`
- **`setup.py`**
  - roboverse_learn: `il/policies/act/detr/setup.py`, `vla/rlds_utils/setup.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/detr/setup.py`
- **`timestamp_accumulator.py`**
  - roboverse_learn: `il/utils/timestamp_accumulator.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/diffusion_policy/diffusion_policy/common/timestamp_accumulator.py`
- **`train.py`**
  - roboverse_learn: `il/train.py`, `il/policies/act/train.py`, `rl/fast_td3/train.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/diffusion_policy/train.py`, `roboverse_learn/algorithms/act/train.py`, `roboverse_learn/train.py`
- **`transformer.py`**
  - roboverse_learn: `il/policies/dp/models/bet/latent_generators/transformer.py`, `il/policies/act/detr/models/transformer.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/detr/models/transformer.py`
- **`utils.py`**
  - roboverse_learn: `il/policies/dp/models/bet/libraries/mingpt/utils.py`, `il/policies/act/utils.py`, `il/policies/dp/models/bet/utils.py`
  - roboverse_learn_old: `roboverse_learn/algorithms/act/utils.py`

---

*Generated on: 2026-01-05 15:46:14*

---

# Functionality Comparison Analysis

This section analyzes whether files with matching names across both versions have the same functionality or different implementations.

## metasim vs metasim_old - Functionality Analysis

### Summary Statistics

- **SAME** (identical or nearly identical functionality): 17 files (32.7%)
- **SIMILAR** (same purpose with implementation differences): 18 files (34.6%)
- **DIFFERENT** (significantly different functionality): 17 files (32.7%)
- **UNABLE_TO_COMPARE**: 0 files (0%)

### SAME - Identical or Nearly Identical Functionality (17 files)

These files have identical or only trivial formatting differences:

1. **sim/blender/__init__.py** - Both export `BlenderEnv` and `BlenderHandler`, identical imports
2. **sim/blender/utils/__init__.py** - Identical exports: `set_direction_to`, `delete_all`, `find_all`
3. **sim/blender/utils/camera_util.py** - Identical camera utility functions for Blender
4. **sim/blender/utils/common_util.py** - Identical utility functions: `delete_all`, `find_all`
5. **sim/pyrep/__init__.py** - Identical export of `PyrepHandler`
6. **utils/__init__.py** - Identical exports: `configclass`, string utilities
7. **utils/camera_util.py** - Identical `get_cam_params` function implementation
8. **utils/color_util.py** - Identical color manipulation utilities
9. **utils/configclass.py** - Identical configuration class decorator
10. **utils/dict.py** - Identical dictionary utility functions
11. **utils/io_util.py** - Identical I/O helper functions
12. **utils/demo_util/__init__.py** - Identical exports: `get_traj`, `load_traj_file`, `save_traj_file`
13. **utils/demo_util/loader.py** - Identical trajectory file loading/saving functions
14. **utils/humanoid_reward_util.py** - Identical reward computation for humanoid tasks
15. **utils/save_util/__init__.py** - Identical export of `save_demo`
16. **utils/string_util.py** - Identical string manipulation utilities
17. **utils/viz_utils.py** - Identical visualization utilities

### SIMILAR - Same Purpose with Notable Differences (18 files)

Files with the same core purpose but implementation improvements or enhancements:

18. **__init__.py**
    - **NEW**: Includes task discovery and Gymnasium registration on package import
    - **OLD**: Empty package file with just docstring
    - Purpose: Package initialization

19. **constants.py**
    - **NEW**: Simplified, only contains `PhysicStateType` and `SimType` enums
    - **OLD**: Contains additional enums: `TaskType`, `BenchmarkType`, `RobotType`, `StateKey`
    - Core physics/sim constants preserved

20. **sim/__init__.py**
    - **NEW**: Exports `BaseSimHandler`, `HybridSimHandler`, `ParallelSimWrapper`
    - **OLD**: Exports `BaseSimHandler`, `EnvWrapper`, `GymEnvWrapper`, `HybridSimEnv`, `IdentityEnvWrapper`
    - Different architecture for environment wrappers

21. **sim/blender/blender.py**
    - **NEW**: Uses new scenario structure, `optional_queries`, `_set_states` method
    - **OLD**: Uses old cfg structure, `set_states` method
    - Same core Blender integration functionality

22. **sim/genesis/__init__.py**
    - **NEW**: Only exports `GenesisHandler`
    - **OLD**: Exports both `GenesisEnv` and `GenesisHandler`
    - Core Genesis support preserved

23. **sim/isaacgym/__init__.py**
    - **NEW**: Only exports `IsaacgymHandler`
    - **OLD**: Exports both `IsaacgymEnv` and `IsaacgymHandler`
    - Core IsaacGym support preserved

24. **sim/mjx/__init__.py**
    - **NEW**: Only exports `MJXHandler`
    - **OLD**: Exports both `MJXEnv` and `MJXHandler`
    - Core MJX support preserved

25. **sim/mujoco/__init__.py**
    - **NEW**: Only exports `MujocoHandler`
    - **OLD**: Exports both `MujocoEnv` and `MujocoHandler`
    - Core MuJoCo support preserved

26. **sim/pybullet/__init__.py**
    - **NEW**: Only exports `PybulletHandler`
    - **OLD**: Exports both `PybulletEnv` and `PybulletHandler`
    - Core PyBullet support preserved

27. **sim/sapien/__init__.py**
    - **NEW**: Commented out exports (handlers not available)
    - **OLD**: Exports both Sapien2 and Sapien3 handlers and envs
    - Architecture changed but core Sapien support intended

28. **utils/demo_util/demo_util.py**
    - **NEW**: 40 lines
    - **OLD**: 44 lines
    - Minor refactoring, same trajectory utilities

29. **utils/demo_util/demo_util_v2.py**
    - Same line count (74), minor implementation differences
    - Same trajectory handling functionality

30. **utils/demo_util/demo_util_v3.py**
    - **NEW**: 89 lines
    - **OLD**: 67 lines  
    - Enhanced with additional features

31. **utils/hf_util.py**
    - **NEW**: 261 lines - Added texture extraction from MDL files, file locking with portalocker
    - **OLD**: 157 lines - Basic HuggingFace download functionality
    - Enhanced asset management

32. **utils/math.py**
    - **NEW**: 1619 lines
    - **OLD**: 1582 lines
    - Additional math utilities (+37 lines)

33. **utils/parse_util.py**
    - **NEW**: 163 lines - Enhanced with OBJ/MTL/texture dependency extraction, MJCF include-xml handling
    - **OLD**: 92 lines - Basic URDF and MJCF mesh extraction
    - Significantly improved asset parsing

34. **utils/setup_util.py**
    - **NEW**: 283 lines
    - **OLD**: 295 lines
    - Minor refactoring (-12 lines)

35. **utils/tensor_util.py**
    - **NEW**: 42 lines
    - **OLD**: 26 lines
    - Enhanced tensor utilities (+16 lines)

### DIFFERENT - Significantly Different Functionality (17 files)

Files with major architectural changes or substantially different functionality:

36. **types.py**
    - **NEW**: Enhanced type system with dataclasses (`ObjectState`, `RobotState`, `CameraState`, `TensorState`), camera orientation conventions (world/ROS/OpenGL)
    - **OLD**: Simpler TypedDict-based types (`ObjectState`, `RobotState`, `EnvState`), basic Obs/Reward/Success types
    - Major refactoring to support tensor-based states

37. **sim/base.py**
    - **NEW**: 315 lines - Abstract base with optional queries, tensor state support, GS background rendering, body/joint reindexing, camera params for GS
    - **OLD**: 327 lines - Task-oriented base with step/reset methods, checker integration, reward/success handling
    - Fundamental architecture change: new version is more modular and query-based

38. **sim/hybrid.py**
    - **NEW**: 96 lines - `HybridSimHandler` class combining physics and render handlers with query support
    - **OLD**: 37 lines - `HybridSimEnv` wrapper class combining two env wrappers
    - Complete redesign of hybrid simulation approach

39. **sim/parallel.py**
    - **NEW**: 207 lines - Simplified worker commands, tensor state joining, removed step/reset/reward methods
    - **OLD**: 251 lines - Full Gymnasium interface with step/reset, individual state handling
    - Refactored for handler-based architecture vs env-based

40. **sim/genesis/genesis.py**
    - **NEW**: 635 lines
    - **OLD**: 264 lines
    - Significant expansion (+371 lines) with enhanced features

41. **sim/isaacgym/isaacgym.py**
    - **NEW**: 1247 lines
    - **OLD**: 922 lines
    - Major expansion (+325 lines) with new capabilities

42. **sim/mjx/mjx.py**
    - **NEW**: 687 lines
    - **OLD**: 592 lines
    - Enhanced implementation (+95 lines)

43. **sim/mjx/mjx_helper.py**
    - **NEW**: 404 lines
    - **OLD**: 283 lines
    - Significant helper utilities added (+121 lines)

44. **sim/mujoco/mujoco.py**
    - **NEW**: 1184 lines - Multi-robot support, GS background rendering, threading locks, camera params for GS, terrain generation
    - **OLD**: 494 lines - Single robot, basic task integration, simpler camera setup
    - Major architectural overhaul (+690 lines)

45. **sim/pybullet/pybullet.py**
    - **NEW**: 537 lines
    - **OLD**: 410 lines
    - Enhanced implementation (+127 lines)

46. **sim/pyrep/pyrep.py**
    - Same line count (97) but implementation differences based on new architecture

47. **sim/sapien/sapien2.py**
    - **NEW**: 522 lines
    - **OLD**: 503 lines
    - Minor enhancements (+19 lines)

48. **sim/sapien/sapien3.py**
    - **NEW**: 682 lines
    - **OLD**: 526 lines
    - Significant enhancements (+156 lines)

49. **utils/state.py**
    - **NEW**: 395 lines - Focused on tensor state joining, dataclass-based states moved to types.py
    - **OLD**: 536 lines - Contains both state dataclasses and conversion utilities
    - Major refactoring: state definitions moved to types.py

50. **utils/humanoid_robot_util.py**
    - **NEW**: 473 lines
    - **OLD**: 389 lines
    - Enhanced humanoid utilities (+84 lines)

51. **utils/save_util/save_util.py**
    - **NEW**: 176 lines
    - **OLD**: 23 lines
    - Massively expanded functionality (+153 lines)

52. **utils/teleop_utils.py**
    - **NEW**: 519 lines
    - **OLD**: 354 lines
    - Significantly enhanced teleoperation utilities (+165 lines)

### Key Architectural Changes in metasim

1. **State Management**: Migration from dict-based `EnvState` to tensor-based `TensorState` with dataclasses
2. **Environment Wrappers**: Simplified from multiple wrapper types to handler-based architecture
3. **Query System**: Introduction of optional queries for extensible data retrieval
4. **Simulator Handlers**: Removed Gymnasium step/reset methods from handlers, now only expose low-level simulation controls
5. **Multi-robot Support**: Enhanced support for multiple robots in single environment (especially MuJoCo)
6. **GS Rendering**: Added Gaussian Splatting background rendering support
7. **Asset Management**: Improved asset downloading and parsing with better dependency tracking
8. **Camera System**: Enhanced camera parameter handling with multiple frame conventions

**Overall Trend**: Significant architectural refactoring moving from a task-oriented, Gymnasium-centric design to a more modular, handler-based design with better separation of concerns and enhanced extensibility through queries.

---

## roboverse_learn vs roboverse_learn_old - Functionality Analysis

### Summary Statistics

- **SAME** (identical functionality): ~25 files (64%)
- **SIMILAR** (same purpose, implementation differences): ~3 files (8%)
- **DIFFERENT** (significantly different functionality): ~3 files (8%)
- **Configuration/Meta files**: ~8 files (20%)

### SAME - Identical Functionality

These files are 100% identical or have only trivial differences (like debug print removal):

1. **backbone.py** - ResNet backbone for DETR (new version removes debug print, cleaner imports)
2. **box_ops.py** - Bounding box utilities and GIoU calculations (100% identical)
3. **checkpoint_util.py** - TopKCheckpointManager for checkpoint management (100% identical)
4. **constants.py** - Task parameters and simulation constants (100% identical)
5. **detr_vae.py** - DETR-VAE model (new version adds loguru import, otherwise identical)
6. **policy.py** - ACTPolicy and CNNMLPPolicy implementations (100% identical)
7. **pytorch_util.py** - PyTorch utility functions (100% identical)
8. **transformer.py** - DETR transformer architecture (100% identical)
9. **position_encoding.py** - Position encoding for DETR
10. **main.py** - DETR main script
11. **misc.py** - Miscellaneous utilities
12. **plot_utils.py** - Plotting utilities
13. **imitate_episodes.py** - Episode imitation script
14. **scripted_policy.py** - Scripted policy implementation
15. **utils.py** (ACT) - ACT utility functions
16-28. **Common utility files** - cv2_util.py, env_util.py, json_logger.py, nested_dict_util.py, normalize_util.py, pose_trajectory_interpolator.py, precise_sleep.py, pymunk_override.py, pymunk_util.py, replay_buffer.py, robomimic_config_util.py, robomimic_util.py, sampler.py, timestamp_accumulator.py (all from diffusion_policy library, identical copies)

### SIMILAR - Same Purpose, Different Implementation

29. **data2zarr_dp.py**
    - **NEW**: 
      - Removes temporary camera dict
      - Adds smart demo folder scanning for successful demonstrations
      - Improves episode validation (checks metadata.json existence)
      - Removes sensordata and point cloud processing (store_rgbd, store_pnt_cloud flags)
      - Cleaner implementation with better error handling
      - Uses actual demo count instead of requested count if insufficient
    - **OLD**: 
      - Has temporary camera configuration dict
      - Basic demo loading
      - Includes sensordata and point cloud processing
    - Purpose: Convert metadata to ZARR format for training

### DIFFERENT - Significantly Different Functionality

30. **base_runner.py**
    - **NEW**: Training runner for imitation learning policies
      - Checkpoint management, model state saving/loading
      - Hydra configuration support
      - Methods: train(), evaluate(), run(), save_checkpoint(), load_checkpoint()
    - **OLD**: Policy execution runner for simulation environments
      - Observation processing, action execution, IK solving
      - Temporal aggregation
      - Methods: process_obs(), get_action(), predict_action(), _solve_ik(), process_action()
    - These are fundamentally different classes serving different purposes in the pipeline

31. **train.py**
    - **NEW**: Clean Hydra-based training entry point
      - Configuration system based
      - Loads runner class dynamically
      - Minimal and framework-oriented
    - **OLD**: Simulation-based training script
      - Uses metasim framework
      - Loads trajectories, initializes environments
      - Runs simulation loop with random actions
      - More experimental/testing oriented
    - Different training paradigms entirely

32. **eval.py**
    - **NEW**: RL evaluation script (rsl_rl framework)
    - **OLD**: IL evaluation script
    - Different purposes (RL vs IL)

### Key Architectural Changes in roboverse_learn

1. **Major Refactoring**: Reorganization from monolithic `algorithms/` structure to cleaner separation:
   - `il/` for imitation learning
   - `rl/` for reinforcement learning
   - `vla/` for vision-language-action models

2. **Maintained Core Components**: ACT policy implementations (DETR, transformers, policies) are nearly identical, suggesting stable algorithm implementations

3. **Improved Infrastructure**: Complete redesign of training infrastructure (base_runner, train.py) for new framework while keeping policy implementations intact

4. **Utility Consolidation**: Common utilities from diffusion_policy consolidated in `il/utils/` directory

5. **Cleaner Imports**: New version uses proper package imports (`roboverse_learn.il.policies.*`) instead of relative imports

6. **Enhanced Data Processing**: data2zarr_dp.py shows improvements in robustness and demo management

**Overall Trend**: The roboverse_learn refactoring focused on **infrastructure modernization** while **preserving proven algorithm implementations**. The core policy code (ACT, DETR) remains stable, while the training/evaluation infrastructure was completely redesigned for better modularity and extensibility.

---

*Functionality analysis completed on: 2026-01-05 15:48:00*
