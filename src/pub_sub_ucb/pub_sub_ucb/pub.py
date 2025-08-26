import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32
from std_msgs.msg import String


class MinimalPublisher(Node):

    def __init__(self):
        super().__init__('publicadorsito') # nombre del nodo
        self.publisher_ = self.create_publisher(Int32, 'mensajito', 10) # aqui se define a la variable publisher, creandola (TIPO STRING)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback) #callback es la funcion de evento
        self.i = 0

    def timer_callback(self):
        msg = Int32() #instancia de mensaje
        msg.data = self.i
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)
        self.i += 1


def main(args=None):
    rclpy.init(args=args)

    minimal_publisher = MinimalPublisher()

    rclpy.spin(minimal_publisher)

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    minimal_publisher.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()