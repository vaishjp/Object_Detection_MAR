from setuptools import setup

package_name = 'robot_vision_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='bhuvana',
    description='Robot Vision Package',
    entry_points={
        'console_scripts': [
            'yolo_node = robot_vision_pkg.yolo_node:main',
            'camera_node = robot_vision_pkg.camera_subscriber:main',
            'decision_node = robot_vision_pkg.decision_node:main',
        ],
    },
)
