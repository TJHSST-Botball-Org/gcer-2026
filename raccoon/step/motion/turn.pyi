from __future__ import annotations
import math as math
from raccoon.foundation import ChassisVelocity
from raccoon.motion import TurnConfig
from raccoon.motion import TurnMotion
import raccoon.step.annotation
from raccoon.step.annotation import dsl
from raccoon.step.annotation import dsl_step
import raccoon.step.condition
from raccoon.step.condition import StopCondition
import raccoon.step.motion.motion_step
from raccoon.step.motion.motion_step import MotionStep
import typing
__all__: list[str] = ['ChassisVelocity', 'MotionStep', 'StopCondition', 'TurnConfig', 'TurnLeft', 'TurnMotion', 'TurnRight', 'dsl', 'dsl_step', 'math']
class TurnLeft(_ConditionalTurn):
    """
    Turn left (counter-clockwise) with angle or condition-based termination.
    
    Uses a PID controller on the IMU heading to rotate the robot in place.
    The controller saturates output at the configured max angular rate,
    producing an implicit trapezoidal velocity profile.
    
    Example::
    
        turn_left(90)
        turn_left(speed=0.5).until(on_black(s))
    """
    __dsl__: typing.ClassVar[raccoon.step.annotation.DslMeta]  # value = DslMeta(hidden=True, name='TurnLeft', tags=('motion', 'turn'))
    __dsl_hidden__: typing.ClassVar[bool] = True
    __dsl_name__: typing.ClassVar[str] = 'TurnLeft'
    __dsl_step__: typing.ClassVar[bool] = True
    __dsl_step_tags__: typing.ClassVar[tuple] = ('motion', 'turn')
    __dsl_tags__: typing.ClassVar[tuple] = ('motion', 'turn')
    _sign: typing.ClassVar[float] = 1.0
    def __init__(self, degrees: float = None, speed: float = 1.0, until: raccoon.step.condition.StopCondition = None):
        ...
class TurnRight(_ConditionalTurn):
    """
    Turn right (clockwise) with angle or condition-based termination.
    
    Uses a PID controller on the IMU heading to rotate the robot in place.
    The controller saturates output at the configured max angular rate,
    producing an implicit trapezoidal velocity profile.
    
    Example::
    
        turn_right(90)
        turn_right(speed=0.5).until(on_black(s))
    """
    __dsl__: typing.ClassVar[raccoon.step.annotation.DslMeta]  # value = DslMeta(hidden=True, name='TurnRight', tags=('motion', 'turn'))
    __dsl_hidden__: typing.ClassVar[bool] = True
    __dsl_name__: typing.ClassVar[str] = 'TurnRight'
    __dsl_step__: typing.ClassVar[bool] = True
    __dsl_step_tags__: typing.ClassVar[tuple] = ('motion', 'turn')
    __dsl_tags__: typing.ClassVar[tuple] = ('motion', 'turn')
    _sign: typing.ClassVar[float] = -1.0
    def __init__(self, degrees: float = None, speed: float = 1.0, until: raccoon.step.condition.StopCondition = None):
        ...
class _ConditionalTurn(raccoon.step.motion.motion_step.MotionStep):
    """
    Base for directional turn steps with optional stop conditions.
    
    Supports two modes:
    - Angle-based: profiled TurnMotion (PID heading control)
    - Condition-based: constant angular velocity until condition triggers
    """
    _sign: typing.ClassVar[float] = 1.0
    def __init__(self, degrees: float = None, speed: float = 1.0, until: raccoon.step.condition.StopCondition = None):
        ...
    def _generate_signature(self) -> str:
        ...
    def on_start(self, robot: GenericRobot) -> None:
        ...
    def on_update(self, robot: GenericRobot, dt: float) -> bool:
        ...
