from tutorial_interfaces.srv import Rotxyz       # CHANGE
import sys
import rclpy
from rclpy.node import Node


class MinimalClientAsync(Node):

    def __init__(self):
        super().__init__('minimal_client_async')
        self.cli = self.create_client(Rotxyz, 'transform')       # CHANGE
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('service not available, waiting again...')
        self.req = Rotxyz.Request()                                   # CHANGE

    def send_request(self,ang1,ang2,ang3,x,y,z):
        self.req.angle1 = ang1
        self.req.angle2 = ang2
        self.req.angle3 = ang3
        self.req.px = x
        self.req.py = y
        self.req.pz = z
        
                      # CHANGE
        self.future = self.cli.call_async(self.req)


def main(args=None):
    rclpy.init(args=args)

    minimal_client = MinimalClientAsync()
    minimal_client.send_request(int(sys.argv[1]),
                                int(sys.argv[2]),
                                int(sys.argv[3]),
                                int(sys.argv[4]),
                                int(sys.argv[5]),
                                int(sys.argv[6])
                                )

    while rclpy.ok():
        rclpy.spin_once(minimal_client)
        if minimal_client.future.done():
            try:
                response = minimal_client.future.result()
            except Exception as e:
                minimal_client.get_logger().info(
                    'Service call failed %r' % (e,))
            else:
                pass#minimal_client.get_logger().info(
                    #'Result of transform %d %d  %d ' %                               # CHANGE
                    #(minimal_client.req.a, minimal_client.req.b, minimal_client.req.c, response.sum)) # CHANGE
            break

    minimal_client.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()