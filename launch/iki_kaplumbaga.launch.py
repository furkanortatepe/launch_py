import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    # Bonus: Parametreleri YAML dosyasindan oku
    params_yaml = os.path.join(
        get_package_share_directory('launch_py'),
        'config',
        'params.yaml'
    )

    # Komut satirindan hiz1 ve hiz2 argumanlarini tanimla
    hiz1_arg = DeclareLaunchArgument(
        'hiz1',
        default_value='2.0',
        description='kt1 namespace altindaki kaplumbaganin dogrusal hizi'
    )
    hiz2_arg = DeclareLaunchArgument(
        'hiz2',
        default_value='1.2',
        description='kt2 namespace altindaki kaplumbaganin dogrusal hizi'
    )

    hiz1 = LaunchConfiguration('hiz1')
    hiz2 = LaunchConfiguration('hiz2')

    # Iki adet turtlesim_node (kt1 ve kt2 namespace'leri ile)
    turtlesim_kt1 = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt1',
        name='turtlesim',
        output='screen'
    )

    turtlesim_kt2 = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt2',
        name='turtlesim',
        output='screen'
    )

    # Her namespace icin farkli parametrelerle daire_param hareket dugumleri
    daire_kt1 = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt1',
        name='daire_param',
        output='screen',
        parameters=[
            params_yaml,
            {'hiz': ParameterValue(hiz1, value_type=float)}
        ]
    )

    daire_kt2 = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt2',
        name='daire_param',
        output='screen',
        parameters=[
            params_yaml,
            {'hiz': ParameterValue(hiz2, value_type=float)}
        ]
    )

    return LaunchDescription([
        hiz1_arg,
        hiz2_arg,
        turtlesim_kt1,
        turtlesim_kt2,
        daire_kt1,
        daire_kt2,
    ])
