from tutorial_interfaces.srv import Rotxyz     # CHANGE

import rclpy
from rclpy.node import Node
import numpy as np

class MinimalService(Node):

    def __init__(self):
        super().__init__('minimal_service')
        self.srv = self.create_service(Rotxyz, 'transform', self.transform_angles)        # CHANGE

    def transform_angles(self, request, response):
        ang1 = request.angle1
        ang2 = request.angle2
        ang3 = request.angle3

        p_i = np.array([[request.px], [request.py], [request.pz]])
        Mz = np.array([[np.cos(ang1),-np.sin(ang1),0],
                      [np.cos(ang1),np.sin(ang1),0],
                      [0,0,1]])
        My = np.array([[np.cos(ang2),0,np.sin(ang2)],
                      [0,1,0],
                      [-np.sin(ang2),0,np.cos(ang2)]])
        
        Mx = np.array([[1,0,0],
                      [0,np.cos(ang3),-np.sin(ang3)],
                      [0,np.sin(ang3),np.cos(ang3)]])
        pf = Mx @ My @ Mz  @ p_i                                                 # CHANGE
        print(pf)
        print(pf.shape)

        response.fx = float(pf[0])
        response.fy = float(pf[1])
        response.fz = float(pf[2])
        return response

def main(args=None):
    rclpy.init(args=args)

    minimal_service = MinimalService()

    rclpy.spin(minimal_service)

    rclpy.shutdown()

if __name__ == '__main__':
    main()