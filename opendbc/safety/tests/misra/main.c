#include "opendbc/safety/safety.h"

// this file is checked by cppcheck

extern uint32_t microsecond_timer_get(void);

// Ignore misra-c2012-8.7 as these functions are only called from libsafety
SAFETY_UNUSED(heartbeat_engaged);

SAFETY_UNUSED(safety_rx_hook);
SAFETY_UNUSED(safety_tx_hook);
SAFETY_UNUSED(safety_fwd_hook);
SAFETY_UNUSED(safety_tick);
SAFETY_UNUSED(set_safety_hooks);

// xnor: same reasoning as above, but these two are called from panda/board/main_comms.c
// and panda/board/main.c (the real firmware build, USB command 0xdf and the main loop
// respectively) rather than libsafety - neither is visible to this test's own narrow
// compilation, which doesn't pull in the panda/ submodule at all. Confirmed real call
// sites exist there before adding this suppression (2026-08-15, xnor-dev resync merge).
SAFETY_UNUSED(mads_set_alternative_experience);
SAFETY_UNUSED(mads_heartbeat_engaged_check);
