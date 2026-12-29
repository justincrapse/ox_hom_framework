from ox.base_objects.ox_node import OXNode
from ox.base_objects.parameter import Parameter
from ox.base_objects.menu import Menu
# node class version: 0.1


class AgentcliptransitiongraphNode(OXNode):
    node_type = 'agentcliptransitiongraph'
    parm_lookup_dict = {'folder01': 'folder01', 'units': 'units', 'computetransitiongraph': 'computetransitiongraph', 'posetolerance': 'posetolerance', 'blendframes': 'blendframes', 'transformgroup': 'transformgroup', 'numtransitionfilters': 'numtransitionfilters', 'transitions': 'transitions', 'visualize_pointradius': 'visualize_pointradius', 'visualize_clipname': 'visualize_clipname', 'visualize_sync_frames': 'visualize_sync_frames', 'sync_frame_spacing': 'sync_frame_spacing'}

    def __init__(self, node=None, ox_parent=None, node_name=None):
        self.ox_parent = ox_parent
        if node:
            self.node = node
        else:
            self.node = self.ox_parent.create_node(node_type_name=self.node_type, node_name=node_name)
        self.node_name = self.node.name()
        super().__init__(node=self.node)
        
        # parm vars:
        self.parm_folder01 = Parameter(parm=self.node.parm('folder01'))
        self.parm_computetransitiongraph = Parameter(parm=self.node.parm('computetransitiongraph'))
        self.parm_posetolerance = Parameter(parm=self.node.parm('posetolerance'))
        self.parm_blendframes = Parameter(parm=self.node.parm('blendframes'))
        self.parm_transformgroup = Parameter(parm=self.node.parm('transformgroup'))
        self.parm_numtransitionfilters = Parameter(parm=self.node.parm('numtransitionfilters'))
        self.parm_transitions = Parameter(parm=self.node.parm('transitions'))
        self.parm_visualize_pointradius = Parameter(parm=self.node.parm('visualize_pointradius'))
        self.parm_visualize_clipname = Parameter(parm=self.node.parm('visualize_clipname'))
        self.parm_visualize_sync_frames = Parameter(parm=self.node.parm('visualize_sync_frames'))
        self.parm_sync_frame_spacing = Parameter(parm=self.node.parm('sync_frame_spacing'))

        
        # parm menu vars:
        self.parm_units = UnitsMenu(parm=self.node.parm('units'))


        # input vars:
        self.input_agent = 'Agent'
        self.input_existing_clip_transition_graph = 'Existing Clip Transition Graph'
        self.input_clip_properties = 'Clip Properties'


# parm menu classes:
class UnitsMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_frames = ("frames", 0)
        self.menu_samples = ("samples", 1)



