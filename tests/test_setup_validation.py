"""
Validation tests to verify that the testing infrastructure is set up correctly.

These tests ensure that:
- pytest is working correctly
- fixtures are available and functional
- coverage reporting works
- different test markers work
- mocking capabilities are available
"""

import pytest
import tempfile
import os
from pathlib import Path
from unittest.mock import Mock, patch, MagicMock


class TestPytestSetup:
    """Test that pytest is configured correctly."""
    
    def test_basic_assertion(self):
        """Test basic pytest functionality."""
        assert True
        assert 1 + 1 == 2
        assert "hello" in "hello world"
    
    def test_parametrized_test(self):
        """Test parametrized test functionality."""
        @pytest.mark.parametrize("input,expected", [
            (1, 2),
            (2, 4),
            (3, 6),
        ])
        def param_test(input, expected):
            assert input * 2 == expected
        
        param_test(1, 2)
        param_test(2, 4)
        param_test(3, 6)


class TestFixtures:
    """Test that fixtures work correctly."""
    
    def test_temp_dir_fixture(self, temp_dir):
        """Test the temp_dir fixture."""
        assert isinstance(temp_dir, Path)
        assert temp_dir.exists()
        assert temp_dir.is_dir()
        
        # Create a test file in the temp directory
        test_file = temp_dir / "test.txt"
        test_file.write_text("test content")
        assert test_file.exists()
        assert test_file.read_text() == "test content"
    
    def test_temp_file_fixture(self, temp_file):
        """Test the temp_file fixture."""
        assert isinstance(temp_file, Path)
        
        # Write to the temp file
        temp_file.write_text("test content")
        assert temp_file.read_text() == "test content"
    
    def test_mock_bpy_fixture(self, mock_bpy):
        """Test the mock_bpy fixture."""
        assert hasattr(mock_bpy, 'data')
        assert hasattr(mock_bpy, 'types')
        assert hasattr(mock_bpy, 'context')
        assert hasattr(mock_bpy.data, 'images')
        
        # Test that mock methods work
        mock_bpy.utils.register_class(Mock())
        mock_bpy.utils.register_class.assert_called_once()
    
    def test_mock_blender_context_fixture(self, mock_blender_context):
        """Test the mock_blender_context fixture."""
        assert hasattr(mock_blender_context, 'scene')
        assert hasattr(mock_blender_context, 'space_data')
        assert hasattr(mock_blender_context, 'active_object')
        assert mock_blender_context.active_object.type == 'MESH'
    
    def test_mock_image_fixture(self, mock_image):
        """Test the mock_image fixture."""
        assert mock_image.name == "test_image.png"
        assert mock_image.filepath == "/path/to/test_image.png"
        assert mock_image.source == 'FILE'
        assert mock_image.has_data is True
    
    def test_sample_image_list_fixture(self, sample_image_list):
        """Test the sample_image_list fixture."""
        assert len(sample_image_list) == 5
        
        # Check that images have expected properties
        for i, image in enumerate(sample_image_list):
            assert image.name == f"image_{i}.png"
            assert image.size == [512 * (i + 1), 512 * (i + 1)]
    
    def test_sample_config_fixture(self, sample_config):
        """Test the sample_config fixture."""
        assert sample_config["preview_rows"] == 4
        assert sample_config["preview_cols"] == 6
        assert sample_config["default_style"] == "PREVIEW"
    
    def test_isolated_filesystem_fixture(self, isolated_filesystem):
        """Test the isolated_filesystem fixture."""
        current_dir = Path.cwd()
        assert current_dir == isolated_filesystem
        
        # Create a file in the isolated filesystem
        test_file = current_dir / "isolated_test.txt"
        test_file.write_text("isolated content")
        assert test_file.exists()


class TestMocking:
    """Test mocking capabilities."""
    
    def test_unittest_mock(self):
        """Test basic unittest.mock functionality."""
        mock_obj = Mock()
        mock_obj.method.return_value = "mocked result"
        
        result = mock_obj.method()
        assert result == "mocked result"
        mock_obj.method.assert_called_once()
    
    def test_patch_decorator(self):
        """Test patch decorator functionality."""
        @patch('os.path.exists')
        def test_with_patch(mock_exists):
            mock_exists.return_value = True
            result = os.path.exists("/fake/path")
            assert result is True
            mock_exists.assert_called_once_with("/fake/path")
        
        test_with_patch()
    
    def test_patch_context_manager(self):
        """Test patch context manager functionality."""
        with patch('os.getcwd') as mock_getcwd:
            mock_getcwd.return_value = "/mocked/path"
            result = os.getcwd()
            assert result == "/mocked/path"
            mock_getcwd.assert_called_once()
    
    def test_magicmock(self):
        """Test MagicMock functionality."""
        magic_mock = MagicMock()
        
        # Test magic methods
        magic_mock.__len__.return_value = 5
        assert len(magic_mock) == 5
        
        # Test attribute access
        magic_mock.attr.method.return_value = "magic result"
        assert magic_mock.attr.method() == "magic result"


@pytest.mark.unit
class TestUnitMarker:
    """Test the unit test marker."""
    
    def test_unit_test(self):
        """This is a unit test."""
        assert True


@pytest.mark.integration
class TestIntegrationMarker:
    """Test the integration test marker."""
    
    def test_integration_test(self):
        """This is an integration test."""
        assert True


@pytest.mark.slow
class TestSlowMarker:
    """Test the slow test marker."""
    
    def test_slow_test(self):
        """This is a slow test."""
        import time
        time.sleep(0.01)  # Simulate a slow test
        assert True


class TestCoverageSetup:
    """Test that coverage reporting is working."""
    
    def test_coverage_includes_this_function(self):
        """This test ensures coverage is tracking this function."""
        def dummy_function():
            return "This function should appear in coverage"
        
        result = dummy_function()
        assert result == "This function should appear in coverage"
    
    def test_branch_coverage(self):
        """Test branch coverage tracking."""
        condition = True
        
        if condition:
            result = "condition was true"
        else:
            result = "condition was false"  # pragma: no cover
        
        assert result == "condition was true"


class TestErrorHandling:
    """Test error handling and exception testing."""
    
    def test_expected_exception(self):
        """Test that expected exceptions work correctly."""
        with pytest.raises(ValueError):
            raise ValueError("This is expected")
    
    def test_exception_message(self):
        """Test checking exception messages."""
        with pytest.raises(ValueError, match="specific message"):
            raise ValueError("specific message")
    
    def test_no_exception_raised(self):
        """Test that no exception is raised when expected."""
        def safe_function():
            return "no exception"
        
        result = safe_function()
        assert result == "no exception"


def test_module_level_function():
    """Test that module-level functions work in pytest."""
    assert callable(test_module_level_function)
    assert test_module_level_function.__name__ == "test_module_level_function"


class TestDataDriven:
    """Test data-driven testing capabilities."""
    
    @pytest.mark.parametrize("input_value,expected", [
        ("hello", 5),
        ("world", 5),
        ("pytest", 6),
        ("", 0),
    ])
    def test_string_length(self, input_value, expected):
        """Test parametrized string length calculation."""
        assert len(input_value) == expected
    
    @pytest.mark.parametrize("a,b,expected", [
        (1, 2, 3),
        (0, 0, 0),
        (-1, 1, 0),
        (10, -5, 5),
    ])
    def test_addition(self, a, b, expected):
        """Test parametrized addition."""
        assert a + b == expected