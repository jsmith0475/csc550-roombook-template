# RoomBook contract (your copy)

The full contract is posted in Canvas (Project module), one section per sprint. Paste each new section here when it's released, so your repository holds the rules you built against.

The hidden tests call these functions exactly as written. Don't rename them or change their arguments.

## Sprint 0 (due Mon Feb 1, tag `sprint-0`)

**`add_room(store, room_id, name, capacity)`** adds a room and returns it as `{"room_id": str, "name": str, "capacity": int}`.
- `room_id` and `name` must be non-blank strings, else `ValidationError`.
- `capacity` must be a whole number (an `int`, not a `bool`, float or string) from 1 to 20 inclusive, else `ValidationError`.
- A `room_id` that already exists raises `ConflictError`.

**`list_rooms(store)`** returns all rooms, sorted by `room_id`. No rooms: an empty list.

## Sprint 1

*(Paste here on Mon Feb 22.)*
