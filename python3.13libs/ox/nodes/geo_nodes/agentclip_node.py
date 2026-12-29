from ox.base_objects.ox_node import OXNode
from ox.base_objects.parameter import Parameter
from ox.base_objects.menu import Menu
# node class version: 0.1


class AgentclipNode(OXNode):
    node_type = 'agentclip::2.0'
    parm_lookup_dict = {'group': 'group', 'clippreview': 'clippreview', 'setcurrentclip': 'setcurrentclip', 'currentclip': 'currentclip', 'setcliptime': 'setcliptime', 'cliptime': 'cliptime', 'applylocomotion': 'applylocomotion', 'locomotionsettings': 'locomotionsettings', 'createlocomotionjoint': 'createlocomotionjoint', 'locomotionnode': 'locomotionnode', 'locomotionorient': 'locomotionorient', 'reload': 'reload', 'clips': 'clips', 'enable1': 'enable1', 'name1': 'name1', 'source1': 'source1', 'chop1': 'chop1', 'usdsource1': 'usdsource1', 'loppath1': 'loppath1', 'usdfile1': 'usdfile1', 'primpattern1': 'primpattern1', 'file1': 'file1', 'keepref1': 'keepref1', 'delayload1': 'delayload1', 'objsubnet1': 'objsubnet1', 'traverseoutputs1': 'traverseoutputs1', 'objpattern1': 'objpattern1', 'objtype1': 'objtype1', 'usdrangemode1': 'usdrangemode1', 'framerange1_1': 'framerange1_1', 'framerange1_2': 'framerange1_2', 'framerange1_3': 'framerange1_3', 'fbxtake1': 'fbxtake1', 'packedinputs1': 'packedinputs1', 'convertunits1': 'convertunits1', 'removenamespaces1': 'removenamespaces1', 'minimalnodes1': 'minimalnodes1', 'keepdeformingshapexforms1': 'keepdeformingshapexforms1', 'fbxoverridesamplerate1': 'fbxoverridesamplerate1', 'fbxsamplerate1': 'fbxsamplerate1', 'converttoinplace1': 'converttoinplace1', 'projectaxis1': 'projectaxis1'}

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
        self.parm_clippreview = Parameter(parm=self.node.parm('clippreview'))
        self.parm_setcurrentclip = Parameter(parm=self.node.parm('setcurrentclip'))
        self.parm_currentclip = Parameter(parm=self.node.parm('currentclip'))
        self.parm_setcliptime = Parameter(parm=self.node.parm('setcliptime'))
        self.parm_cliptime = Parameter(parm=self.node.parm('cliptime'))
        self.parm_applylocomotion = Parameter(parm=self.node.parm('applylocomotion'))
        self.parm_locomotionsettings = Parameter(parm=self.node.parm('locomotionsettings'))
        self.parm_createlocomotionjoint = Parameter(parm=self.node.parm('createlocomotionjoint'))
        self.parm_locomotionnode = Parameter(parm=self.node.parm('locomotionnode'))
        self.parm_locomotionorient = Parameter(parm=self.node.parm('locomotionorient'))
        self.parm_reload = Parameter(parm=self.node.parm('reload'))
        self.parm_clips = Parameter(parm=self.node.parm('clips'))
        self.parm_enable1 = Parameter(parm=self.node.parm('enable1'))
        self.parm_name1 = Parameter(parm=self.node.parm('name1'))
        self.parm_chop1 = Parameter(parm=self.node.parm('chop1'))
        self.parm_loppath1 = Parameter(parm=self.node.parm('loppath1'))
        self.parm_usdfile1 = Parameter(parm=self.node.parm('usdfile1'))
        self.parm_primpattern1 = Parameter(parm=self.node.parm('primpattern1'))
        self.parm_file1 = Parameter(parm=self.node.parm('file1'))
        self.parm_keepref1 = Parameter(parm=self.node.parm('keepref1'))
        self.parm_delayload1 = Parameter(parm=self.node.parm('delayload1'))
        self.parm_objsubnet1 = Parameter(parm=self.node.parm('objsubnet1'))
        self.parm_traverseoutputs1 = Parameter(parm=self.node.parm('traverseoutputs1'))
        self.parm_objpattern1 = Parameter(parm=self.node.parm('objpattern1'))
        self.parm_objtype1 = Parameter(parm=self.node.parm('objtype1'))
        self.parm_framerange1_1 = Parameter(parm=self.node.parm('framerange1_1'))
        self.parm_framerange1_2 = Parameter(parm=self.node.parm('framerange1_2'))
        self.parm_framerange1_3 = Parameter(parm=self.node.parm('framerange1_3'))
        self.parm_fbxtake1 = Parameter(parm=self.node.parm('fbxtake1'))
        self.parm_packedinputs1 = Parameter(parm=self.node.parm('packedinputs1'))
        self.parm_convertunits1 = Parameter(parm=self.node.parm('convertunits1'))
        self.parm_removenamespaces1 = Parameter(parm=self.node.parm('removenamespaces1'))
        self.parm_minimalnodes1 = Parameter(parm=self.node.parm('minimalnodes1'))
        self.parm_keepdeformingshapexforms1 = Parameter(parm=self.node.parm('keepdeformingshapexforms1'))
        self.parm_fbxoverridesamplerate1 = Parameter(parm=self.node.parm('fbxoverridesamplerate1'))
        self.parm_fbxsamplerate1 = Parameter(parm=self.node.parm('fbxsamplerate1'))
        self.parm_converttoinplace1 = Parameter(parm=self.node.parm('converttoinplace1'))
        self.parm_projectaxis1 = Parameter(parm=self.node.parm('projectaxis1'))

        
        # parm menu vars:
        self.parm_source1 = Source1Menu(parm=self.node.parm('source1'))
        self.parm_usdsource1 = Usdsource1Menu(parm=self.node.parm('usdsource1'))
        self.parm_usdrangemode1 = Usdrangemode1Menu(parm=self.node.parm('usdrangemode1'))


        # input vars:
        self.input_agents = 'Agents'
        self.input_motionclip = 'MotionClip'


# parm menu classes:
class Source1Menu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_character_rig = ("subnet", 0)
        self.menu_fbx = ("fbx", 1)
        self.menu_file = ("file", 2)
        self.menu_chop = ("chop", 3)
        self.menu_usd = ("usd", 4)
        self.menu_motionclip = ("sop", 5)


class Usdsource1Menu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_lop = ("lop", 0)
        self.menu_file = ("file", 1)


class Usdrangemode1Menu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_stage = ("stage", 0)
        self.menu_skeleton_animation = ("skelanimation", 1)
        self.menu_use_specific = ("specific", 2)



