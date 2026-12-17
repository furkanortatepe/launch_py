import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class DaireParamNode(Node):
    def __init__(self):
        super().__init__('daire_param')

        # Dogrusal ve acisal hiz parametreleri
        self.declare_parameter('hiz', 2.0)
        self.declare_parameter('acisal_hiz', 1.2)

        self.cmd_pub = self.create_publisher(Twist, 'turtle1/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.hareket_callback)
        self.log_timer = self.create_timer(2.0, self.log_callback)

        hiz = float(self.get_parameter('hiz').value)
        acisal_hiz = float(self.get_parameter('acisal_hiz').value)
        self.get_logger().info(
            f'daire_param baslatildi ({self.get_namespace()}) -> '
            f'hiz: {hiz:.2f}, acisal_hiz: {acisal_hiz:.2f}'
        )

    def hareket_callback(self):
        hiz = float(self.get_parameter('hiz').value)
        acisal_hiz = float(self.get_parameter('acisal_hiz').value)

        msg = Twist()
        msg.linear.x = hiz
        msg.angular.z = acisal_hiz
        self.cmd_pub.publish(msg)

    def log_callback(self):
        hiz = float(self.get_parameter('hiz').value)
        acisal_hiz = float(self.get_parameter('acisal_hiz').value)
        self.get_logger().info(
            f'[{self.get_namespace()}] Daire ciziliyor | '
            f'linear.x={hiz:.2f}, angular.z={acisal_hiz:.2f}'
        )


def main(args=None):
    rclpy.init(args=args)
    node = DaireParamNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
