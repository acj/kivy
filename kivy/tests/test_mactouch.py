"""
Unit tests for mactouch input provider
"""
import pytest


class TestMacMotionEvent:
    """Test MacMotionEvent class"""

    def test_macmotionevent_velocity_profile(self):
        """Test that MacMotionEvent includes mov profile for velocity"""
        # Skip if not on macOS or KIVY_DOC is set
        try:
            from kivy.input.providers.mactouch import MacMotionEvent
        except (ImportError, Exception):
            pytest.skip("mactouch provider not available")

        # Create a MacMotionEvent with position, size, and velocity
        args = (0.5, 0.5, 0.1, 0.01, -0.02)  # x, y, size, vx, vy
        event = MacMotionEvent('test_device', 1, args)

        # Check that the profile includes 'mov' for velocity
        assert 'mov' in event.profile, \
            "MacMotionEvent should include 'mov' in profile"
        assert 'pos' in event.profile, \
            "MacMotionEvent should include 'pos' in profile"
        assert 'shape' in event.profile, \
            "MacMotionEvent should include 'shape' in profile"

    def test_macmotionevent_velocity_attributes(self):
        """Test that MacMotionEvent properly stores velocity attributes"""
        try:
            from kivy.input.providers.mactouch import MacMotionEvent
        except (ImportError, Exception):
            pytest.skip("mactouch provider not available")

        # Create event with velocity data
        vx, vy = 0.015, -0.023
        args = (0.3, 0.7, 0.05, vx, vy)
        event = MacMotionEvent('test_device', 2, args)

        # Check that velocity attributes are set correctly
        assert hasattr(event, 'X'), "MacMotionEvent should have X attribute"
        assert hasattr(event, 'Y'), "MacMotionEvent should have Y attribute"
        assert event.X == vx, f"Expected X={vx}, got {event.X}"
        assert event.Y == vy, f"Expected Y={vy}, got {event.Y}"

    def test_macmotionevent_without_velocity(self):
        """Test that MacMotionEvent works with old-style args (no velocity)"""
        try:
            from kivy.input.providers.mactouch import MacMotionEvent
        except (ImportError, Exception):
            pytest.skip("mactouch provider not available")

        # Create event without velocity data (backward compatibility)
        args = (0.4, 0.6, 0.08)
        event = MacMotionEvent('test_device', 3, args)

        # Should still work, with default velocity of 0.0
        assert hasattr(event, 'X'), "MacMotionEvent should have X attribute"
        assert hasattr(event, 'Y'), "MacMotionEvent should have Y attribute"
        assert event.X == 0.0, f"Expected default X=0.0, got {event.X}"
        assert event.Y == 0.0, f"Expected default Y=0.0, got {event.Y}"

    def test_macmotionevent_move_updates_velocity(self):
        """Test that move() properly updates velocity"""
        try:
            from kivy.input.providers.mactouch import MacMotionEvent
        except (ImportError, Exception):
            pytest.skip("mactouch provider not available")

        # Create initial event
        args = (0.5, 0.5, 0.1, 0.01, -0.02)
        event = MacMotionEvent('test_device', 4, args)

        initial_x, initial_y = event.X, event.Y

        # Move to new position with new velocity
        new_vx, new_vy = 0.03, -0.04
        new_args = (0.6, 0.4, 0.1, new_vx, new_vy)
        event.move(new_args)

        # Check that velocity was updated
        assert event.X == new_vx, \
            f"Expected X={new_vx} after move, got {event.X}"
        assert event.Y == new_vy, \
            f"Expected Y={new_vy} after move, got {event.Y}"
        assert event.X != initial_x or event.Y != initial_y, \
            "Velocity should have changed after move"
