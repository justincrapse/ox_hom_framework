from ox.base_objects.ox_node import OXNode
from ox.base_objects.parameter import Parameter
from ox.base_objects.menu import Menu
# node class version: 0.1


class AgentcollisionlayerNode(OXNode):
    node_type = 'agentcollisionlayer::2.0'
    parm_lookup_dict = {'agentgroup': 'agentgroup', 'layername': 'layername', 'sourcecopy': 'sourcecopy', 'sourcelayer': 'sourcelayer', 'keepexternalref': 'keepexternalref', 'setascurrentlayer': 'setascurrentlayer', 'setascollisionlayer': 'setascollisionlayer', 'group': 'group', 'clearoverrides': 'clearoverrides', 'stash_setup': 'stash_setup', 'stash_transform': 'stash_transform', 'stash_maxconcavity': 'stash_maxconcavity', 'folder0': 'folder0', 'unpackskinshapesfrom': 'unpackskinshapesfrom', 'skinlayers': 'skinlayers', 'generateshapesgroup': 'generateshapesgroup', 'outputconvexhulls': 'outputconvexhulls', 'algorithm': 'algorithm', 'maxconcavity': 'maxconcavity', 'outputbasicshapes': 'outputbasicshapes', 'basicshape': 'basicshape', 'folder1': 'folder1', 'displayguidesatrest': 'displayguidesatrest', 'displaycollisionshapes': 'displaycollisionshapes', 'displayintersections': 'displayintersections'}

    def __init__(self, node=None, ox_parent=None, node_name=None):
        self.ox_parent = ox_parent
        if node:
            self.node = node
        else:
            self.node = self.ox_parent.create_node(node_type_name=self.node_type, node_name=node_name)
        self.node_name = self.node.name()
        super().__init__(node=self.node)
        
        # parm vars:
        self.parm_agentgroup = Parameter(parm=self.node.parm('agentgroup'))
        self.parm_layername = Parameter(parm=self.node.parm('layername'))
        self.parm_sourcecopy = Parameter(parm=self.node.parm('sourcecopy'))
        self.parm_sourcelayer = Parameter(parm=self.node.parm('sourcelayer'))
        self.parm_keepexternalref = Parameter(parm=self.node.parm('keepexternalref'))
        self.parm_setascurrentlayer = Parameter(parm=self.node.parm('setascurrentlayer'))
        self.parm_setascollisionlayer = Parameter(parm=self.node.parm('setascollisionlayer'))
        self.parm_group = Parameter(parm=self.node.parm('group'))
        self.parm_clearoverrides = Parameter(parm=self.node.parm('clearoverrides'))
        self.parm_stash_setup = Parameter(parm=self.node.parm('stash_setup'))
        self.parm_stash_transform = Parameter(parm=self.node.parm('stash_transform'))
        self.parm_stash_maxconcavity = Parameter(parm=self.node.parm('stash_maxconcavity'))
        self.parm_folder0 = Parameter(parm=self.node.parm('folder0'))
        self.parm_skinlayers = Parameter(parm=self.node.parm('skinlayers'))
        self.parm_generateshapesgroup = Parameter(parm=self.node.parm('generateshapesgroup'))
        self.parm_outputconvexhulls = Parameter(parm=self.node.parm('outputconvexhulls'))
        self.parm_maxconcavity = Parameter(parm=self.node.parm('maxconcavity'))
        self.parm_outputbasicshapes = Parameter(parm=self.node.parm('outputbasicshapes'))
        self.parm_folder1 = Parameter(parm=self.node.parm('folder1'))
        self.parm_displayguidesatrest = Parameter(parm=self.node.parm('displayguidesatrest'))
        self.parm_displaycollisionshapes = Parameter(parm=self.node.parm('displaycollisionshapes'))
        self.parm_displayintersections = Parameter(parm=self.node.parm('displayintersections'))

        
        # parm menu vars:
        self.parm_unpackskinshapesfrom = UnpackskinshapesfromMenu(parm=self.node.parm('unpackskinshapesfrom'))
        self.parm_algorithm = AlgorithmMenu(parm=self.node.parm('algorithm'))
        self.parm_basicshape = BasicshapeMenu(parm=self.node.parm('basicshape'))


        # input vars:
        self.input_agents = 'Agents'


# parm menu classes:
class UnpackskinshapesfromMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_current_layers = ("currentlayers", 0)
        self.menu_all_layers = ("alllayers", 1)


class AlgorithmMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_shrinkwrap = ("shrinkwrap", 0)
        self.menu_convex_decomposition = ("convexdecomp", 1)


class BasicshapeMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_box = ("box", 0)
        self.menu_capsule = ("capsule", 1)
        self.menu_sphere = ("sphere", 2)



