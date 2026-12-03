# H3 Duration to Length (Frames)

Converts desired duration (in seconds) to length (in frames), conforming to MiniMax H3 length formula (*17 \* k + 5*).

## Inputs

| Parameter        | Type   | Description                   |
|------------------|--------|-------------------------------|
| `duration`       | FLOAT  | Desired duration (in seconds) |
| `fps`            | FLOAT  | Intended frame rate           |

## Outputs

| Output  | Type  | Description                                                                |
|---------|-------|----------------------------------------------------------------------------|
| `length`| FLOAT | Length in frames, snapped to the MiniMax H3 length formula (*17 \* k + 5*) |
| `fps`   | FLOAT | (Optional) FPS variable passthrough for Set/Get, etc.                      |
