from ox.base_objects.ox_node import OXNode
from ox.base_objects.parameter import Parameter
from ox.base_objects.menu import Menu
# node class version: 0.1


class AgentdefinitioncacheNode(OXNode):
    node_type = 'agentdefinitioncache'
    parm_lookup_dict = {'loadfromdisk': 'loadfromdisk', 'keepexternalref': 'keepexternalref', 'reload': 'reload', 'folder_cache': 'folder_cache', 'restframe': 'restframe', 'agentname': 'agentname', 'cachedir': 'cachedir', 'execute': 'execute', 'mkpath': 'mkpath', 'bakerig': 'bakerig', 'rig': 'rig', 'bakelayers': 'bakelayers', 'layers': 'layers', 'bakeshapes': 'bakeshapes', 'shapelib': 'shapelib', 'bakeclip': 'bakeclip', 'clips': 'clips', 'baketransformgroups': 'baketransformgroups', 'transformgroups': 'transformgroups', 'bakemetadata': 'bakemetadata', 'metadata': 'metadata', 'bakeattributes': 'bakeattributes', 'attributes': 'attributes', 'folder_properties': 'folder_properties', 'currentlayers': 'currentlayers', 'collisionlayers': 'collisionlayers', 'currentclip': 'currentclip', 'setclipoffset': 'setclipoffset', 'clipoffset': 'clipoffset', 'applylocomotion': 'applylocomotion'}

    def __init__(self, node=None, ox_parent=None, node_name=None):
        self.ox_parent = ox_parent
        if node:
            self.node = node
        else:
            self.node = self.ox_parent.create_node(node_type_name=self.node_type, node_name=node_name)
        self.node_name = self.node.name()
        super().__init__(node=self.node)
        
        # parm vars:
        self.parm_loadfromdisk = Parameter(parm=self.node.parm('loadfromdisk'))
        self.parm_keepexternalref = Parameter(parm=self.node.parm('keepexternalref'))
        self.parm_reload = Parameter(parm=self.node.parm('reload'))
        self.parm_folder_cache = Parameter(parm=self.node.parm('folder_cache'))
        self.parm_restframe = Parameter(parm=self.node.parm('restframe'))
        self.parm_agentname = Parameter(parm=self.node.parm('agentname'))
        self.parm_cachedir = Parameter(parm=self.node.parm('cachedir'))
        self.parm_execute = Parameter(parm=self.node.parm('execute'))
        self.parm_mkpath = Parameter(parm=self.node.parm('mkpath'))
        self.parm_bakerig = Parameter(parm=self.node.parm('bakerig'))
        self.parm_rig = Parameter(parm=self.node.parm('rig'))
        self.parm_bakelayers = Parameter(parm=self.node.parm('bakelayers'))
        self.parm_layers = Parameter(parm=self.node.parm('layers'))
        self.parm_bakeshapes = Parameter(parm=self.node.parm('bakeshapes'))
        self.parm_shapelib = Parameter(parm=self.node.parm('shapelib'))
        self.parm_bakeclip = Parameter(parm=self.node.parm('bakeclip'))
        self.parm_clips = Parameter(parm=self.node.parm('clips'))
        self.parm_baketransformgroups = Parameter(parm=self.node.parm('baketransformgroups'))
        self.parm_transformgroups = Parameter(parm=self.node.parm('transformgroups'))
        self.parm_bakemetadata = Parameter(parm=self.node.parm('bakemetadata'))
        self.parm_metadata = Parameter(parm=self.node.parm('metadata'))
        self.parm_bakeattributes = Parameter(parm=self.node.parm('bakeattributes'))
        self.parm_attributes = Parameter(parm=self.node.parm('attributes'))
        self.parm_folder_properties = Parameter(parm=self.node.parm('folder_properties'))
        self.parm_currentlayers = Parameter(parm=self.node.parm('currentlayers'))
        self.parm_collisionlayers = Parameter(parm=self.node.parm('collisionlayers'))
        self.parm_currentclip = Parameter(parm=self.node.parm('currentclip'))
        self.parm_setclipoffset = Parameter(parm=self.node.parm('setclipoffset'))
        self.parm_clipoffset = Parameter(parm=self.node.parm('clipoffset'))
        self.parm_applylocomotion = Parameter(parm=self.node.parm('applylocomotion'))

        
        # parm menu vars:


        # input vars:
        self.input_agent = 'Agent'


# parm menu classes:

