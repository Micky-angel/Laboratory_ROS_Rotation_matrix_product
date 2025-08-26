import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/miguelsilva/Documents/8th_semester/robotics/folder_ws/src/install/rotations_pkg'
