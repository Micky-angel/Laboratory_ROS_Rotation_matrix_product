import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class Squarer(Node):
    def __init__(self):
        super().__init__('mixto_case')
        self.sub = self.create_subscription(Int32, 'mensajito', self.processo, 10)

        self.pub = self.create_publisher(Int32, 'mensajito_2', 10)

    def processo(self, msg: Int32):
        
        out = Int32()

        out.data = msg.data * msg.data
        self.pub.publish(out)

        self.get_logger().info(f'El rewsultado {msg.data}^2 = {out.data}')

def main(args=None):
    rclpy.init(args=args)
    node = Squarer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
