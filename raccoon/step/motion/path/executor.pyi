"""
PathExecutor — runs a compiled plan with smooth segment transitions.

Drives the unified control loop: cycle the active motion, watch for
condition / distance / angle / opaque completion, then transition to the
next segment with the appropriate warm-vs-cold start, executing any side
actions in between.

Middlewares are invoked at well-defined hook points (path start/end,
segment start/end, cold start) and may return a ``Correction`` that the
motion factory consumes when constructing the next motion.
"""
from __future__ import annotations
import asyncio as asyncio
import math as math
from raccoon.motion import LinearAxis
from raccoon.step.motion.path.ir import Correction
from raccoon.step.motion.path.ir import Segment
from raccoon.step.motion.path.ir import SideAction
from raccoon.step.motion.path.motion_factory import create_motion
from raccoon.step.motion.path.passes.lowering import flatten_steps
from raccoon.step.motion.path.passes.lowering import is_same_type
import typing
__all__: list[str] = ['ANGLE_TOL_RAD', 'Correction', 'DISTANCE_TOL_M', 'LinearAxis', 'PathExecutor', 'PathNode', 'Segment', 'SideAction', 'asyncio', 'create_motion', 'flatten_steps', 'is_same_type', 'math']
class PathExecutor:
    """
    Runs a compiled plan against a robot.
    
    The executor owns the control loop, manages segment transitions
    (warm/cold start), executes side actions at transition points, and
    fans out hook calls to registered middlewares.
    """
    DEFAULT_HZ: typing.ClassVar[int] = 100
    def __init__(self, nodes: list[PathNode | None], deferred: list[tuple[int, 'Defer']], spline_step: 'Step' | None = None, middlewares: list['PathMiddleware'] | None = None, hz: int = 100) -> None:
        ...
    def _mw_cold_start(self, seg: Segment, robot: 'GenericRobot') -> None:
        ...
    def _mw_path_end(self, robot: 'GenericRobot') -> None:
        ...
    def _mw_path_start(self, robot: 'GenericRobot') -> None:
        ...
    def _mw_segment_end(self, seg: Segment, robot: 'GenericRobot') -> None:
        ...
    def _mw_segment_start(self, seg: Segment, is_first: bool, robot: 'GenericRobot') -> Correction | None:
        ...
    def run(self, robot: 'GenericRobot') -> None:
        ...
def _advance_past_side_actions(robot: 'GenericRobot', nodes: list[PathNode | None], start_idx: int, bg_tasks: list[asyncio.Task], deferred_map: dict[int, 'Defer']) -> int:
    """
    Execute consecutive side actions from ``start_idx``.
    
    Resolves any Defer placeholders encountered along the way.  Returns
    the index of the next ``Segment`` node (or ``len(nodes)``).
    """
def _check_segment_reached(robot: 'GenericRobot', seg: Segment, seg_origin: float, correction: Correction | None = None) -> bool:
    """
    Manual position check for non-terminal segments.
    
    Compares odometry-based distance traveled against the (possibly
    corrected) segment target.  Used instead of the C++ check when the
    profile target is inflated with overshoot.
    """
def _get_position_offset(robot: 'GenericRobot', seg: Segment) -> float:
    """
    Get the current odometry position to use as offset for warm-start.
    """
def _has_reached_target(motion, seg: Segment) -> bool:
    """
    Did the motion reach its distance/angle target?
    
    Used for the **last** segment where the profile naturally decelerates
    to zero at the target.  Opaque segments (follow_line, spline) are
    always checked via ``is_finished()``.
    """
def _is_last_segment(nodes: list[PathNode | None], current_idx: int) -> bool:
    """
    Are there no more Segment nodes after ``current_idx``?
    
    Unresolved Defer placeholders (``None``) are treated as potential
    segments (conservative — no overshoot, profile decelerates).
    """
def _resolve_node_at(robot: 'GenericRobot', nodes: list[PathNode | None], idx: int, deferred_map: dict[int, 'Defer']) -> None:
    """
    Resolve a Defer placeholder at ``idx`` in-place.
    
    The Defer factory is called with the robot's *current* state, so
    heading-dependent steps like ``turn_to_heading_right`` compute the
    correct angle at the actual transition point — not at path start.
    
    If the Defer resolves to a composite, the resulting nodes are spliced
    into ``nodes`` replacing the single ``None`` placeholder, and any
    deferred-map indices after ``idx`` are shifted.
    """
ANGLE_TOL_RAD: float = 0.035
DISTANCE_TOL_M: float = 0.005
PathNode: typing._UnionGenericAlias  # value = typing.Union[raccoon.step.motion.path.ir.Segment, raccoon.step.motion.path.ir.SideAction]
