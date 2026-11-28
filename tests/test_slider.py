import unittest
from unittest.mock import patch

import pygame

from pygame_widgets.slider import Slider
from pygame_widgets.mouse import Mouse, MouseState


class SliderResizeTests(unittest.TestCase):
    def testResizeUpdatesDrawingAndHitTesting(self):
        for vertical in (False, True):
            with self.subTest(vertical=vertical):
                surface = pygame.Surface((180, 180))
                slider = Slider(surface, 40, 40, 12, 12, vertical=vertical, draggableAnywhere=False,
                                min=20, max=100, initial=60, handleColour=(255, 0, 0))
                if vertical:
                    slider.setWidth(30)
                    slider.set('height', 100)
                    hitPoint = (75, 90)
                    capPoint = (55, 30)
                else:
                    slider.set('width', 100)
                    slider.setHeight(30)
                    hitPoint = (90, 75)
                    capPoint = (150, 55)

                slider.draw()
                self.assertEqual(surface.get_at(capPoint)[:3], slider.colour)
                self.assertEqual(surface.get_at(hitPoint)[:3], slider.handleColour)
                self.assertTrue(slider.contains(*hitPoint))
                self.assertEqual(slider.getValue(), 60)

    def testExplicitRadiiSurviveResize(self):
        slider = Slider(pygame.Surface((180, 180)), 40, 40, 100, 12, handleRadius=5)
        slider.setHeight(30)
        self.assertEqual(slider.handleRadius, 5)
        slider.handleRadius = 8
        slider.radius = 4
        slider.set('height', 20)
        self.assertEqual((slider.handleRadius, slider.radius), (8, 4))

    def testChangingRangeBeforeWidth(self):
        slider = Slider(pygame.Surface((180, 180)), 40, 40, 30, 10, min=20, max=100)
        slider.max = 220
        slider.setWidth(100)
        with patch.object(Mouse, 'getMousePos', return_value=(65, 45)), \
                patch.object(Mouse, 'getMouseState', return_value=MouseState.CLICK):
            slider.listen([])
        self.assertEqual(slider.getValue(), 70)
