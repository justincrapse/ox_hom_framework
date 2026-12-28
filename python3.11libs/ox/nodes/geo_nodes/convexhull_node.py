from ox.base_objects.ox_node import OXNode
from ox.base_objects.parameter import Parameter
from ox.base_objects.menu import Menu
# node class version: 0.1


class ConvexhullNode(OXNode):
    node_type = 'shrinkwrap::2.0'
    parm_lookup_dict = {'group': 'group', 'type': 'type', 'planesrc': 'planesrc', 'planeoriginx': 'planeoriginx', 'planeoriginy': 'planeoriginy', 'planeoriginz': 'planeoriginz', 'planedist': 'planedist', 'planenormalx': 'planenormalx', 'planenormaly': 'planenormaly', 'planenormalz': 'planenormalz', 'shrinkamount': 'shrinkamount', 'preserveattribs': 'preserveattribs', 'removeinlinepoints': 'removeinlinepoints'}

    def __init__(self, node=None, ox_parent=None, node_name=None):
        self.ox_parent = ox_parent
        if node:
            self.node = node
        else:
            self.node = self.ox_parent.create_node(node_type_name=self.node_type, node_name=node_name)
        self.node_name = self.node.name()
        super().__init__(node=self.node)
        
        # parm vars:
        self.parm_group = Parameter(parm=self.node.parm('group'))
        self.parm_planeoriginx = Parameter(parm=self.node.parm('planeoriginx'))
        self.parm_planeoriginy = Parameter(parm=self.node.parm('planeoriginy'))
        self.parm_planeoriginz = Parameter(parm=self.node.parm('planeoriginz'))
        self.parm_planedist = Parameter(parm=self.node.parm('planedist'))
        self.parm_planenormalx = Parameter(parm=self.node.parm('planenormalx'))
        self.parm_planenormaly = Parameter(parm=self.node.parm('planenormaly'))
        self.parm_planenormalz = Parameter(parm=self.node.parm('planenormalz'))
        self.parm_shrinkamount = Parameter(parm=self.node.parm('shrinkamount'))
        self.parm_preserveattribs = Parameter(parm=self.node.parm('preserveattribs'))
        self.parm_removeinlinepoints = Parameter(parm=self.node.parm('removeinlinepoints'))

        
        # parm menu vars:
        self.parm_type = TypeMenu(parm=self.node.parm('type'))
        self.parm_planesrc = PlanesrcMenu(parm=self.node.parm('planesrc'))


        # input vars:
        self.input_points_for_convex_hull = 'Points for Convex Hull'


# parm menu classes:
class TypeMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_d_3 = ("xyz", 0)
        self.menu_d_2 = ("xy", 1)


class PlanesrcMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_fit_plane = ("fitplane", 0)
        self.menu_select_projection_plane = ("setprojplane", 1)



