"""Re-export all state symbols so external import sites need no changes."""

from fablethread.state.chronicle import (
    append_chronicle,
    append_event,
    append_prompts,
    load_last_narration,
    load_recent_turns,
    remove_last_chronicle_turn,
    remove_last_event,
)
from fablethread.state.delta_builder import (
    apply_delta,
    reconcile_delta,
)
from fablethread.state.inventory import (
    normalize_inventory_id,
    resolve_inventory_canonical_id,
    resolve_inventory_remove_target,
)
from fablethread.state.io import (
    init_save_dir,
    load_state,
    save_state,
)
from fablethread.state.npcs import (
    touch_compendium_order,
)

__all__ = [
    "append_chronicle",
    "append_event",
    "append_prompts",
    "apply_delta",
    "init_save_dir",
    "load_last_narration",
    "load_recent_turns",
    "load_state",
    "normalize_inventory_id",
    "reconcile_delta",
    "remove_last_chronicle_turn",
    "remove_last_event",
    "resolve_inventory_canonical_id",
    "resolve_inventory_remove_target",
    "save_state",
    "touch_compendium_order",
]
