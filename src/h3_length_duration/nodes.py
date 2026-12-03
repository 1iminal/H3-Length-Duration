import math


def _snap_h3_ceil(raw_length: float, min_k: int = 5) -> int:
    k = max(min_k, math.ceil((raw_length - 5) / 17.0))
    return 17 * k + 5


class H3LengthFrames:

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "length": (
                    "INT",
                    {
                        "default": 124,  # 5.0s at 24 FPS (k = 7)
                        "min": 5,
                        "max": 10000,  # Uncapped upper limit
                        "step": 17,  # UI arrow steps align with 17k + 5
                        "display": "number",
                        "tooltip": "Desired length (in frames). H3's trained range is ~124-362",
                    },
                ),
            }
        }

    RETURN_TYPES = ("INT",)
    RETURN_NAMES = ("length",)
    FUNCTION = "snap_length"
    CATEGORY = "video/minimax"

    def snap_length(self, length: int) -> tuple[int]:
        return (_snap_h3_ceil(length),)


class H3DurationToLength:

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "duration": (
                    "FLOAT",
                    {
                        "default": 5.0,
                        "min": 0.1,
                        "max": 600.0,
                        "step": 0.5,
                        "display": "number",
                        "tooltip": "Desired duration (in seconds). H3's trained range is ~5-15 seconds",
                    },
                ),
                "fps": (
                    "FLOAT",
                    {
                        "default": 24.0,
                        "min": 1.0,
                        "max": 120.0,
                        "step": 0.01,
                        "display": "number",
                        "tooltip": "Intended frame rate (min 1, max 120).",
                    },
                ),
            }
        }

    RETURN_TYPES = ("INT", "FLOAT",)
    RETURN_NAMES = ("length", "fps",)
    FUNCTION = "duration_to_length"
    CATEGORY = "video/minimax"

    def duration_to_length(self, duration: float, fps: int = 24) -> tuple[int]:
        raw_length = duration * fps
        return (_snap_h3_ceil(raw_length), fps,)


NODE_CLASS_MAPPINGS = {
    "H3LengthFrames": H3LengthFrames,
    "H3DurationToLength": H3DurationToLength,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "H3LengthFrames": "H3 Length (Frames)",
    "H3DurationToLength": "H3 Duration to Length (Frames)",
}
