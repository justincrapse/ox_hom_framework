from ox.base_objects.ox_node import OXNode
from ox.base_objects.parameter import Parameter
from ox.base_objects.menu import Menu
# node class version: 0.1


class AgentNode(OXNode):
    node_type = 'agent'
    parm_lookup_dict = {'group': 'group', 'agentname': 'agentname', 'currentlayer': 'currentlayer', 'collisionlayer': 'collisionlayer', 'currentclip': 'currentclip', 'clipoffset': 'clipoffset', 'applylocomotion': 'applylocomotion', 'attriboverride': 'attriboverride', 'keepprimitives': 'keepprimitives', 'reload': 'reload', 'input': 'input', 'usdsource': 'usdsource', 'loppath': 'loppath', 'usdfile': 'usdfile', 'skelrootpath': 'skelrootpath', 'purpose': 'purpose', 'fbxfile': 'fbxfile', 'importmaterials': 'importmaterials', 'convertunits': 'convertunits', 'removenamespaces': 'removenamespaces', 'cachedir': 'cachedir', 'rig': 'rig', 'layers': 'layers', 'shapelib': 'shapelib', 'clips': 'clips', 'transformgroups': 'transformgroups', 'metadata': 'metadata', 'keepexternalref': 'keepexternalref', 'delayloadclips': 'delayloadclips', 'objsubnet': 'objsubnet', 'traverseoutputs': 'traverseoutputs', 'objpattern': 'objpattern', 'objtype': 'objtype', 'minimalnodes': 'minimalnodes', 'keepdeformingshapexforms': 'keepdeformingshapexforms', 'converttopolysoups': 'converttopolysoups', 'loadaspolysoups': 'loadaspolysoups', 'includeunusedregions': 'includeunusedregions', 'layername': 'layername', 'layerboundsscale': 'layerboundsscale', 'generatecollision': 'generatecollision', 'collisionname': 'collisionname', 'clipname': 'clipname', 'fbxclipname': 'fbxclipname', 'fbxoverridesamplerate': 'fbxoverridesamplerate', 'fbxsamplerate': 'fbxsamplerate', 'choppath': 'choppath', 'rangemode': 'rangemode', 'usdrangemode': 'usdrangemode', 'f1': 'f1', 'f2': 'f2', 'f3': 'f3', 'shiftstart': 'shiftstart', 'createlocomotionjoint': 'createlocomotionjoint', 'inplace': 'inplace', 'locomotionnode': 'locomotionnode', 'locomotionlookat': 'locomotionlookat', 'fbxlocomotionnode': 'fbxlocomotionnode', 'fbxlocomotionlookat': 'fbxlocomotionlookat', 'usdlocomotionnode': 'usdlocomotionnode', 'usdlocomotionlookat': 'usdlocomotionlookat', 'locomotionprojectaxis': 'locomotionprojectaxis', 'firstframepivot': 'firstframepivot'}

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
        self.parm_agentname = Parameter(parm=self.node.parm('agentname'))
        self.parm_currentlayer = Parameter(parm=self.node.parm('currentlayer'))
        self.parm_collisionlayer = Parameter(parm=self.node.parm('collisionlayer'))
        self.parm_currentclip = Parameter(parm=self.node.parm('currentclip'))
        self.parm_clipoffset = Parameter(parm=self.node.parm('clipoffset'))
        self.parm_applylocomotion = Parameter(parm=self.node.parm('applylocomotion'))
        self.parm_attriboverride = Parameter(parm=self.node.parm('attriboverride'))
        self.parm_keepprimitives = Parameter(parm=self.node.parm('keepprimitives'))
        self.parm_reload = Parameter(parm=self.node.parm('reload'))
        self.parm_loppath = Parameter(parm=self.node.parm('loppath'))
        self.parm_usdfile = Parameter(parm=self.node.parm('usdfile'))
        self.parm_skelrootpath = Parameter(parm=self.node.parm('skelrootpath'))
        self.parm_purpose = Parameter(parm=self.node.parm('purpose'))
        self.parm_fbxfile = Parameter(parm=self.node.parm('fbxfile'))
        self.parm_importmaterials = Parameter(parm=self.node.parm('importmaterials'))
        self.parm_convertunits = Parameter(parm=self.node.parm('convertunits'))
        self.parm_removenamespaces = Parameter(parm=self.node.parm('removenamespaces'))
        self.parm_cachedir = Parameter(parm=self.node.parm('cachedir'))
        self.parm_rig = Parameter(parm=self.node.parm('rig'))
        self.parm_layers = Parameter(parm=self.node.parm('layers'))
        self.parm_shapelib = Parameter(parm=self.node.parm('shapelib'))
        self.parm_clips = Parameter(parm=self.node.parm('clips'))
        self.parm_transformgroups = Parameter(parm=self.node.parm('transformgroups'))
        self.parm_metadata = Parameter(parm=self.node.parm('metadata'))
        self.parm_keepexternalref = Parameter(parm=self.node.parm('keepexternalref'))
        self.parm_delayloadclips = Parameter(parm=self.node.parm('delayloadclips'))
        self.parm_objsubnet = Parameter(parm=self.node.parm('objsubnet'))
        self.parm_traverseoutputs = Parameter(parm=self.node.parm('traverseoutputs'))
        self.parm_objpattern = Parameter(parm=self.node.parm('objpattern'))
        self.parm_objtype = Parameter(parm=self.node.parm('objtype'))
        self.parm_minimalnodes = Parameter(parm=self.node.parm('minimalnodes'))
        self.parm_keepdeformingshapexforms = Parameter(parm=self.node.parm('keepdeformingshapexforms'))
        self.parm_converttopolysoups = Parameter(parm=self.node.parm('converttopolysoups'))
        self.parm_loadaspolysoups = Parameter(parm=self.node.parm('loadaspolysoups'))
        self.parm_includeunusedregions = Parameter(parm=self.node.parm('includeunusedregions'))
        self.parm_layername = Parameter(parm=self.node.parm('layername'))
        self.parm_layerboundsscale = Parameter(parm=self.node.parm('layerboundsscale'))
        self.parm_generatecollision = Parameter(parm=self.node.parm('generatecollision'))
        self.parm_collisionname = Parameter(parm=self.node.parm('collisionname'))
        self.parm_clipname = Parameter(parm=self.node.parm('clipname'))
        self.parm_fbxclipname = Parameter(parm=self.node.parm('fbxclipname'))
        self.parm_fbxoverridesamplerate = Parameter(parm=self.node.parm('fbxoverridesamplerate'))
        self.parm_fbxsamplerate = Parameter(parm=self.node.parm('fbxsamplerate'))
        self.parm_choppath = Parameter(parm=self.node.parm('choppath'))
        self.parm_f1 = Parameter(parm=self.node.parm('f1'))
        self.parm_f2 = Parameter(parm=self.node.parm('f2'))
        self.parm_f3 = Parameter(parm=self.node.parm('f3'))
        self.parm_shiftstart = Parameter(parm=self.node.parm('shiftstart'))
        self.parm_createlocomotionjoint = Parameter(parm=self.node.parm('createlocomotionjoint'))
        self.parm_inplace = Parameter(parm=self.node.parm('inplace'))
        self.parm_locomotionnode = Parameter(parm=self.node.parm('locomotionnode'))
        self.parm_locomotionlookat = Parameter(parm=self.node.parm('locomotionlookat'))
        self.parm_fbxlocomotionnode = Parameter(parm=self.node.parm('fbxlocomotionnode'))
        self.parm_fbxlocomotionlookat = Parameter(parm=self.node.parm('fbxlocomotionlookat'))
        self.parm_usdlocomotionnode = Parameter(parm=self.node.parm('usdlocomotionnode'))
        self.parm_usdlocomotionlookat = Parameter(parm=self.node.parm('usdlocomotionlookat'))
        self.parm_locomotionprojectaxis = Parameter(parm=self.node.parm('locomotionprojectaxis'))
        self.parm_firstframepivot = Parameter(parm=self.node.parm('firstframepivot'))

        
        # parm menu vars:
        self.parm_input = InputMenu(parm=self.node.parm('input'))
        self.parm_usdsource = UsdsourceMenu(parm=self.node.parm('usdsource'))
        self.parm_rangemode = RangemodeMenu(parm=self.node.parm('rangemode'))
        self.parm_usdrangemode = UsdrangemodeMenu(parm=self.node.parm('usdrangemode'))


        # input vars:
        self.input_points_to_spawn_agents = 'Points to spawn agents'


# parm menu classes:
class InputMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_character_rig = ("scene", 0)
        self.menu_agent_definition_cache = ("disk", 1)
        self.menu_fbx = ("fbx", 2)
        self.menu_usd = ("usd", 3)


class UsdsourceMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_lop = ("lop", 0)
        self.menu_file = ("file", 1)


class RangemodeMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_scene = ("scene", 0)
        self.menu_use_specific = ("specific", 1)


class UsdrangemodeMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_stage = ("stage", 0)
        self.menu_skeleton_animation = ("skelanimation", 1)
        self.menu_use_specific = ("specific", 2)



