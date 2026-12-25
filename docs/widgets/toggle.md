# Toggle

Allows switching between true and false options

## Example Usage

Read `toggle.getValue()` after `pygame_widgets.update(events)` to include
clicks from the current frame. It returns `True` when the toggle is on and
`False` when it is off. In this example, a green light appears when it is on.

```Python
import pygame

import pygame_widgets
from pygame_widgets.toggle import Toggle

pygame.init()
win = pygame.display.set_mode((1000, 600))

toggle = Toggle(win, 100, 100, 100, 40)

while True:
    events = pygame.event.get()
    if any(event.type == pygame.QUIT for event in events):
        break

    win.fill((255, 255, 255))

    pygame_widgets.update(events)

    if toggle.getValue():
        pygame.draw.circle(win, (0, 150, 0), (260, 120), 12)

    pygame.display.update()

pygame.quit()
```

Call `toggle.toggle()` to switch the value without running the `onClick`
callback. See [Visibility and Input](common.md#visibility-and-input) to
hide the toggle or disable clicks without changing its value.

## Optional Parameters

| Parameter | Description | Type | Default |
| :---: | --- | :---: | :---: |
| startOn | Default value. | bool | False |
| onColour | Colour of toggle when on. | (int, int, int) | (141, 185, 244) |
| offColour | Colour of toggle when off. | (int, int, int) | (150, 150, 150) |
| handleOnColour | Thickness of toggle handle when on. | (int, int, int) | (26, 115, 232) |
| handleOffColour | Thickness of toggle handle when off. | (int, int, int) | (200, 200, 200) |
| handleRadius | Radius of handle. | int | height / 1.3 |