import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'launch_py'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'),
            glob(os.path.join('launch', '*launch.[pxy][yma]*'))),
        (os.path.join('share', package_name, 'config'),
            glob(os.path.join('config', '*.yaml'))),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Furkan Ortatepe',
    maintainer_email='furkanortatepe31@gmail.com',
    description='Iki kaplumbagayi farkli namespace (kt1, kt2), YAML parametreleri ve komut satiri argumanlari (hiz1, hiz2) ile baslatan ROS 2 launch paketi',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'daire_param = launch_py.daire_param:main',
        ],
    },
)
