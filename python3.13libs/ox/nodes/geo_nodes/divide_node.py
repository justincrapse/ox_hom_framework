from ox.base_objects.ox_node import OXNode
from ox.base_objects.parameter import Parameter
from ox.base_objects.menu import Menu
# node class version: 0.1


class DivideNode(OXNode):
    node_type = 'divide'
    parm_lookup_dict = {'group': 'group', 'convex': 'convex', 'usemaxsides': 'usemaxsides', 'numsides': 'numsides', 'planar': 'planar', 'plantol': 'plantol', 'noslivers': 'noslivers', 'avoidsmallangles': 'avoidsmallangles', 'smooth': 'smooth', 'weight1': 'weight1', 'weight2': 'weight2', 'divs': 'divs', 'brick': 'brick', 'sizex': 'sizex', 'sizey': 'sizey', 'sizez': 'sizez', 'offsetx': 'offsetx', 'offsety': 'offsety', 'offsetz': 'offsetz', 'anglex': 'anglex', 'angley': 'angley', 'anglez': 'anglez', 'fixsharededges': 'fixsharededges', 'removesh': 'removesh', 'dual': 'dual', 'dualattribstoswap': 'dualattribstoswap'}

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
        self.parm_convex = Parameter(parm=self.node.parm('convex'))
        self.parm_usemaxsides = Parameter(parm=self.node.parm('usemaxsides'))
        self.parm_numsides = Parameter(parm=self.node.parm('numsides'))
        self.parm_planar = Parameter(parm=self.node.parm('planar'))
        self.parm_plantol = Parameter(parm=self.node.parm('plantol'))
        self.parm_noslivers = Parameter(parm=self.node.parm('noslivers'))
        self.parm_avoidsmallangles = Parameter(parm=self.node.parm('avoidsmallangles'))
        self.parm_smooth = Parameter(parm=self.node.parm('smooth'))
        self.parm_weight1 = Parameter(parm=self.node.parm('weight1'))
        self.parm_weight2 = Parameter(parm=self.node.parm('weight2'))
        self.parm_divs = Parameter(parm=self.node.parm('divs'))
        self.parm_brick = Parameter(parm=self.node.parm('brick'))
        self.parm_sizex = Parameter(parm=self.node.parm('sizex'))
        self.parm_sizey = Parameter(parm=self.node.parm('sizey'))
        self.parm_sizez = Parameter(parm=self.node.parm('sizez'))
        self.parm_offsetx = Parameter(parm=self.node.parm('offsetx'))
        self.parm_offsety = Parameter(parm=self.node.parm('offsety'))
        self.parm_offsetz = Parameter(parm=self.node.parm('offsetz'))
        self.parm_anglex = Parameter(parm=self.node.parm('anglex'))
        self.parm_angley = Parameter(parm=self.node.parm('angley'))
        self.parm_anglez = Parameter(parm=self.node.parm('anglez'))
        self.parm_fixsharededges = Parameter(parm=self.node.parm('fixsharededges'))
        self.parm_removesh = Parameter(parm=self.node.parm('removesh'))
        self.parm_dual = Parameter(parm=self.node.parm('dual'))
        self.parm_dualattribstoswap = Parameter(parm=self.node.parm('dualattribstoswap'))

        
        # parm menu vars:


        # input vars:
        self.input_input_geometry = 'Input Geometry'
        self.input_rest_geometry = 'Rest Geometry'


# parm menu classes:

