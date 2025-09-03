import os
import tempfile
import pytest
from pathlib import Path
from unittest.mock import Mock, MagicMock


@pytest.fixture
def temp_dir():
    """Create a temporary directory for tests that gets cleaned up automatically."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        yield Path(tmp_dir)


@pytest.fixture
def temp_file():
    """Create a temporary file for tests that gets cleaned up automatically."""
    with tempfile.NamedTemporaryFile(mode='w+', delete=False) as tmp_file:
        yield Path(tmp_file.name)
    
    # Clean up the file after the test
    try:
        os.unlink(tmp_file.name)
    except FileNotFoundError:
        pass


@pytest.fixture
def mock_bpy():
    """Mock the bpy module for testing Blender addon functionality."""
    mock_bpy = MagicMock()
    
    # Mock common bpy structures
    mock_bpy.data.images = []
    mock_bpy.types.Scene = MagicMock()
    mock_bpy.props.EnumProperty = MagicMock()
    mock_bpy.props.StringProperty = MagicMock()
    mock_bpy.props.BoolProperty = MagicMock()
    mock_bpy.props.IntProperty = MagicMock()
    mock_bpy.props.PointerProperty = MagicMock()
    mock_bpy.utils.register_class = MagicMock()
    mock_bpy.utils.unregister_class = MagicMock()
    mock_bpy.context.scene = MagicMock()
    mock_bpy.context.space_data = MagicMock()
    mock_bpy.context.active_object = MagicMock()
    mock_bpy.app.handlers.depsgraph_update_post = MagicMock()
    
    return mock_bpy


@pytest.fixture
def mock_blender_context():
    """Mock Blender context for testing."""
    context = MagicMock()
    context.scene = MagicMock()
    context.space_data = MagicMock()
    context.space_data.image = None
    context.active_object = MagicMock()
    context.active_object.type = 'MESH'
    context.active_object.active_material = MagicMock()
    context.screen.areas = []
    
    return context


@pytest.fixture
def mock_image():
    """Mock Blender image datablock for testing."""
    image = MagicMock()
    image.name = "test_image.png"
    image.filepath = "/path/to/test_image.png"
    image.source = 'FILE'
    image.has_data = True
    image.users = 1
    image.use_fake_user = False
    image.packed_file = None
    image.size = [1024, 1024]
    image.depth = 32
    
    return image


@pytest.fixture
def sample_image_list():
    """Create a sample list of mock images for testing."""
    images = []
    for i in range(5):
        image = MagicMock()
        image.name = f"image_{i}.png"
        image.filepath = f"/path/to/image_{i}.png"
        image.source = 'FILE'
        image.has_data = True
        image.users = 1 if i < 3 else 0  # First 3 have users, last 2 don't
        image.use_fake_user = i == 4  # Last one is fake user
        image.packed_file = None if i != 2 else MagicMock()  # Third one is packed
        image.size = [512 * (i + 1), 512 * (i + 1)]
        image.depth = 24
        images.append(image)
    
    return images


@pytest.fixture
def mock_addon_preferences():
    """Mock addon preferences for testing."""
    prefs = MagicMock()
    prefs.style = 'PREVIEW'
    prefs.rows = 4
    prefs.cols = 6
    prefs.clean_enabled = False
    prefs.clear_mode = 'NO USERS'
    prefs.info = False
    prefs.image_id = 0
    
    return prefs


@pytest.fixture(autouse=True)
def reset_environment():
    """Reset environment variables and state before each test."""
    # Store original environment
    original_env = dict(os.environ)
    
    yield
    
    # Restore original environment
    os.environ.clear()
    os.environ.update(original_env)


@pytest.fixture
def sample_config():
    """Provide sample configuration data for tests."""
    return {
        "preview_rows": 4,
        "preview_cols": 6,
        "default_style": "PREVIEW",
        "clean_enabled": False,
        "show_info": True,
    }


class MockBlenderOperator:
    """Mock Blender operator for testing."""
    
    def __init__(self):
        self.bl_idname = "test.operator"
        self.bl_label = "Test Operator"
        self.bl_description = "Test operator description"
    
    def execute(self, context):
        return {'FINISHED'}
    
    @classmethod
    def poll(cls, context):
        return True


@pytest.fixture
def mock_operator():
    """Provide a mock Blender operator for testing."""
    return MockBlenderOperator()


@pytest.fixture
def isolated_filesystem(temp_dir):
    """Change to a temporary directory for the test and restore afterwards."""
    original_cwd = os.getcwd()
    os.chdir(temp_dir)
    
    yield temp_dir
    
    os.chdir(original_cwd)