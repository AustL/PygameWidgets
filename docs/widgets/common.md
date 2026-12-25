# Common

Functionality provided and required for all widgets.

## Visibility and Input

| Method | Effect |
| --- | --- |
| `widget.hide()` | Stop drawing the widget and ignore user input. |
| `widget.show()` | Draw the widget again on the next update. |
| `widget.disable()` | Ignore user input without hiding the widget. |
| `widget.enable()` | Allow the widget to respond to input when visible. |

Hiding a widget does not erase pixels from the previous frame. Redraw the
background before calling `pygame_widgets.update(events)` in your game loop.
If you disable a widget, hiding and showing it leaves it disabled.

## Mandatory Parameters

_Note: Mandatory parameters must be supplied in order._

| Parameter | Description | Type |
| :---: | --- | :---: |
| win | Surface to be displayed on. | pygame.Surface |
| x | X-coordinate of top left. | int |
| y | Y-coordinate of top left. | int |
| width | Width of button in pixels. | int |
| height | Height of button in pixels. | int |