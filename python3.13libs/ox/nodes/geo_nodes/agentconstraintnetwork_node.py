from ox.base_objects.ox_node import OXNode
from ox.base_objects.parameter import Parameter
from ox.base_objects.menu import Menu
# node class version: 0.1


class AgentconstraintnetworkNode(OXNode):
    node_type = 'agentconstraintnetwork::2.0'
    parm_lookup_dict = {'group': 'group', 'jointconfigmetadata': 'jointconfigmetadata', 'pinrootshapes': 'pinrootshapes', 'positionlimitstiffness': 'positionlimitstiffness', 'positionlimitdampingratio': 'positionlimitdampingratio', 'angularlimitstiffness': 'angularlimitstiffness', 'angularlimitdampingratio': 'angularlimitdampingratio', 'softness': 'softness', 'constraintforcemixing': 'constraintforcemixing', 'biasfactor': 'biasfactor', 'relaxationfactor': 'relaxationfactor', 'positioncfm': 'positioncfm', 'positionerp': 'positionerp', 'showguides': 'showguides', 'folder0': 'folder0', 'guidegeoscale': 'guidegeoscale'}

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
        self.parm_jointconfigmetadata = Parameter(parm=self.node.parm('jointconfigmetadata'))
        self.parm_pinrootshapes = Parameter(parm=self.node.parm('pinrootshapes'))
        self.parm_positionlimitstiffness = Parameter(parm=self.node.parm('positionlimitstiffness'))
        self.parm_positionlimitdampingratio = Parameter(parm=self.node.parm('positionlimitdampingratio'))
        self.parm_angularlimitstiffness = Parameter(parm=self.node.parm('angularlimitstiffness'))
        self.parm_angularlimitdampingratio = Parameter(parm=self.node.parm('angularlimitdampingratio'))
        self.parm_softness = Parameter(parm=self.node.parm('softness'))
        self.parm_constraintforcemixing = Parameter(parm=self.node.parm('constraintforcemixing'))
        self.parm_biasfactor = Parameter(parm=self.node.parm('biasfactor'))
        self.parm_relaxationfactor = Parameter(parm=self.node.parm('relaxationfactor'))
        self.parm_positioncfm = Parameter(parm=self.node.parm('positioncfm'))
        self.parm_positionerp = Parameter(parm=self.node.parm('positionerp'))
        self.parm_showguides = Parameter(parm=self.node.parm('showguides'))
        self.parm_folder0 = Parameter(parm=self.node.parm('folder0'))
        self.parm_guidegeoscale = Parameter(parm=self.node.parm('guidegeoscale'))

        
        # parm menu vars:


        # input vars:
        self.input_agents = 'Agents'


# parm menu classes:

