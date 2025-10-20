# Funciones para interpretar landmarks y devolver posición/gesto simple

FINGERTIP_IDS = [4, 8, 12, 16, 20]  # thumb, index, middle, ring, pinky
FINGER_PIP_IDS = [3, 6, 10, 14, 18]  # approximate PIP joints for comparison

def get_hand_position(landmarks_px, frame_size, thresh=0.25):
    # landmarks_px: list of (id,x,y). Usa wrist (id 0) para posición relativa.
    # frame_size: (w, h)
    if not landmarks_px:
        return None
    w, h = frame_size
    # find wrist
    wrist = next((p for p in landmarks_px if p[0] == 0), None)
    if not wrist:
        return None
    _, x, y = wrist
    cx, cy = w // 2, h // 2
    dx = (x - cx) / w
    dy = (y - cy) / h
    if abs(dx) > abs(dy):
        if dx < -thresh:
            return "left"
        elif dx > thresh:
            return "right"
    else:
        if dy < -thresh:
            return "up"
        elif dy > thresh:
            return "down"
    return "center"

def count_fingers(landmarks_px):
    if not landmarks_px:
        return 0
    id_to_xy = {i:(x,y) for (i,x,y) in landmarks_px}
    count = 0
    # For index..pinky: tip y < pip y -> finger up (coordinate system origin top-left)
    for tip_id, pip_id in zip(FINGERTIP_IDS[1:], FINGER_PIP_IDS[1:]):
        tip = id_to_xy.get(tip_id)
        pip = id_to_xy.get(pip_id)
        if tip and pip and tip[1] < pip[1]:
            count += 1
    # thumb: compare x (simple heuristic)
    thumb_tip = id_to_xy.get(FINGERTIP_IDS[0])
    thumb_ip = id_to_xy.get(FINGER_PIP_IDS[0])
    if thumb_tip and thumb_ip:
        if abs(thumb_tip[0] - thumb_ip[0]) > 20:
            count += 1
    return count

def interpret_gesture(landmarks_px, frame_size):
    pos = get_hand_position(landmarks_px, frame_size)
    fingers = count_fingers(landmarks_px)
    is_open = fingers >= 4
    return {"position": pos, "fingers": fingers, "open": is_open}
