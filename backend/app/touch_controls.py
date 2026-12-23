
def generate_touch_controls():
    return {
        "platform": "android",
        "controls": {
            "movement": "virtual_joystick",
            "camera": "swipe",
            "jump": "button",
            "attack": "button",
            "dodge": "button",
            "special_attack": "button"
        },
        "supports_landscape": True,
        "supports_multiple_touches": True
    }
