from setuptools import setup
import os
from glob import glob

package_name = 'assgn'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        # Required for ROS 2
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),

        # package.xml
        ('share/' + package_name, ['package.xml']),

        # Launch files
        (os.path.join('share', package_name, 'launch'),
            glob('launch/*.py')),

        # Worlds
        (os.path.join('share', package_name, 'worlds'),
            glob('worlds/*')),

        # RViz configs
        (os.path.join('share', package_name, 'rviz'),
            glob('rviz/*')),

        # Models (URDF, xacro, gazebo)
        (os.path.join('share', package_name, 'models'),
            glob('models/*')),

        # Meshes
        (os.path.join('share', package_name, 'meshes'),
            glob('meshes/**/*', recursive=True)),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ubuntu',
    maintainer_email='ubuntu@todo.todo',
    description='ASSGN autonomous robot simulation',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'tonystarklogic = assgn.tonystarklogic:main',
        ],
    },
)
