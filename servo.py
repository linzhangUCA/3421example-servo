from machine import Pin, PWM
from math import pi


class Servo:
    def __init__(self, sig_id) -> None:
        self.sig_pin = PWM(Pin(sig_id), freq=50)
        # Constants
        self._MIN_DUTY_NS = 500_000
        self._DUTY_NS_RANGE = 2_000_000
        # Variables
        self._targ_duty_ns = 1_500_000
        self.set_angle_rad(0.0)

    def set_angle_deg(self, target_degree=0.0):
        pass

    def set_angle_rad(self, targ_rad=0.0):
        """Map [-pi/2, pi/2] to [500_000, 2_500_000] nanoseconds"""
        assert -pi / 2 <= targ_rad <= pi / 2
        self._targ_duty_ns = (
            self._MIN_DUTY_NS + (targ_rad + pi * 0.5) / pi * self._DUTY_NS_RANGE
        )
        self.sig_pin.duty_ns(int(self._targ_duty_ns))


if __name__ == "__main__":
    s = Servo(6)
