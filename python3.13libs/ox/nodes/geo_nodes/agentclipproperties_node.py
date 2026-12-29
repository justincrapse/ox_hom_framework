from ox.base_objects.ox_node import OXNode
from ox.base_objects.parameter import Parameter
from ox.base_objects.menu import Menu
# node class version: 0.1


class AgentclippropertiesNode(OXNode):
    node_type = 'agentclipproperties'
    parm_lookup_dict = {'units': 'units', 'rangetype': 'rangetype', 'enableclippreview': 'enableclippreview', 'clippreview': 'clippreview', 'numclips': 'numclips'}

    def __init__(self, node=None, ox_parent=None, node_name=None):
        self.ox_parent = ox_parent
        if node:
            self.node = node
        else:
            self.node = self.ox_parent.create_node(node_type_name=self.node_type, node_name=node_name)
        self.node_name = self.node.name()
        super().__init__(node=self.node)
        
        # parm vars:
        self.parm_enableclippreview = Parameter(parm=self.node.parm('enableclippreview'))
        self.parm_clippreview = Parameter(parm=self.node.parm('clippreview'))
        self.parm_numclips = Parameter(parm=self.node.parm('numclips'))

        
        # parm menu vars:
        self.parm_units = UnitsMenu(parm=self.node.parm('units'))
        self.parm_rangetype = RangetypeMenu(parm=self.node.parm('rangetype'))


        # input vars:
        self.input_agent = 'Agent'


# parm menu classes:
class UnitsMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_frames = ("frames", 0)
        self.menu_samples = ("samples", 1)


class RangetypeMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_inclusive = ("inclusive", 0)
        self.menu_exclusive = ("exclusive", 1)



