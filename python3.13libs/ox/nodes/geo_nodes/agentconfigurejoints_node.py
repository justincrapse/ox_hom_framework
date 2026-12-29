from ox.base_objects.ox_node import OXNode
from ox.base_objects.parameter import Parameter
from ox.base_objects.menu import Menu
# node class version: 0.1


class AgentconfigurejointsNode(OXNode):
    node_type = 'agentconfigurejoints::2.0'
    parm_lookup_dict = {'agentgroup': 'agentgroup', 'group': 'group', 'filterbycollisionlayer': 'filterbycollisionlayer', 'jointconfigmetadata': 'jointconfigmetadata', 'clearoverrides': 'clearoverrides', 'stash_parms': 'stash_parms', 'computelimits': 'computelimits', 'computelimitsfolder': 'computelimitsfolder', 'clipname': 'clipname', 'limitsjointgrp': 'limitsjointgrp', 'rord': 'rOrd', 'folder0': 'folder0', 'displayguidesatrest': 'displayguidesatrest', 'displayrotationlimits': 'displayrotationlimits', 'displayjointsoutsidelimits': 'displayjointsoutsidelimits', 'guidegeoscale': 'guidegeoscale'}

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
        self.parm_group = Parameter(parm=self.node.parm('group'))
        self.parm_filterbycollisionlayer = Parameter(parm=self.node.parm('filterbycollisionlayer'))
        self.parm_jointconfigmetadata = Parameter(parm=self.node.parm('jointconfigmetadata'))
        self.parm_clearoverrides = Parameter(parm=self.node.parm('clearoverrides'))
        self.parm_stash_parms = Parameter(parm=self.node.parm('stash_parms'))
        self.parm_computelimits = Parameter(parm=self.node.parm('computelimits'))
        self.parm_computelimitsfolder = Parameter(parm=self.node.parm('computelimitsfolder'))
        self.parm_clipname = Parameter(parm=self.node.parm('clipname'))
        self.parm_limitsjointgrp = Parameter(parm=self.node.parm('limitsjointgrp'))
        self.parm_folder0 = Parameter(parm=self.node.parm('folder0'))
        self.parm_displayguidesatrest = Parameter(parm=self.node.parm('displayguidesatrest'))
        self.parm_displayrotationlimits = Parameter(parm=self.node.parm('displayrotationlimits'))
        self.parm_displayjointsoutsidelimits = Parameter(parm=self.node.parm('displayjointsoutsidelimits'))
        self.parm_guidegeoscale = Parameter(parm=self.node.parm('guidegeoscale'))

        
        # parm menu vars:
        self.parm_rord = RordMenu(parm=self.node.parm('rOrd'))


        # input vars:
        self.input_agents = 'Agents'


# parm menu classes:
class RordMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_rx_ry_rz = ("xyz", 0)
        self.menu_rx_rz_ry = ("xzy", 1)
        self.menu_ry_rx_rz = ("yxz", 2)
        self.menu_ry_rz_rx = ("yzx", 3)
        self.menu_rz_rx_ry = ("zxy", 4)
        self.menu_rz_ry_rx = ("zyx", 5)



