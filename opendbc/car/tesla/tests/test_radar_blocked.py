from opendbc.can import CANPacker
from opendbc.car import Bus
from opendbc.car.tesla.radar_interface import RadarInterface, RADAR_START_ADDR, RADAR_MSG_COUNT
from opendbc.car.tesla.values import DBC, CAR, CANBUS
from opendbc.car.structs import CarParams


def run(car, **status):
  CP = CarParams(carFingerprint=car, radarUnavailable=False)
  ri = RadarInterface(CP)
  packer = CANPacker(DBC[car][Bus.radar])
  out = None
  for n in range(1, 20):
    msgs = [packer.make_can_msg("RadarStatus", CANBUS.radar, status)]
    for i in range(RADAR_MSG_COUNT // 2):
      msgs.append(packer.make_can_msg(f"RadarPoint{i}_A", CANBUS.radar, {"Index": i, "Tracked": int(i == 0), "LongDist": 30}))
      msgs.append(packer.make_can_msg(f"RadarPoint{i}_B", CANBUS.radar, {"Index2": i}))
    assert msgs[-1][0] == RADAR_START_ADDR + RADAR_MSG_COUNT - 1
    out = ri.update([(n * 50_000_000, msgs)]) or out
  return out


class TestRadarBlocked:
  def test_clear_radar(self):
    rr = run(CAR.TESLA_MODEL_S_HW3)
    assert not rr.errors.radarBlocked and not rr.errors.radarFault and len(rr.points) == 1

  def test_blocked_is_not_a_fault(self):
    rr = run(CAR.TESLA_MODEL_S_HW3, sensorBlocked=1)
    assert rr.errors.radarBlocked and not rr.errors.radarFault and len(rr.points) == 0

  def test_dynamics_error_still_faults(self):
    assert run(CAR.TESLA_MODEL_S_HW3, vehDynamicsError=1).errors.radarFault
    assert run(CAR.TESLA_MODEL_S_HW3, vehDynamicsError=1, sensorBlocked=1).errors.radarFault

  def test_other_cars_unchanged(self):
    rr = run(CAR.TESLA_MODEL_3, sensorBlocked=1)
    assert rr.errors.radarFault and not rr.errors.radarBlocked
