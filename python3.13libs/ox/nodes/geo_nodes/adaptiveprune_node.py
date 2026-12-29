from ox.base_objects.ox_node import OXNode
from ox.base_objects.parameter import Parameter
from ox.base_objects.menu import Menu
# node class version: 0.1


class AdaptivepruneNode(OXNode):
    node_type = 'adaptiveprune'
    parm_lookup_dict = {'folder1': 'folder1', 'group': 'group', 'elemtype': 'elemtype', 'folder3': 'folder3', 'seed': 'seed', 'seedattrib': 'seedattrib', 'pointscaleattrib': 'pointscaleattrib', 'curvewidthattrib': 'curvewidthattrib', 'screensizeunit': 'screensizeunit', 'normscreensize': 'normscreensize', 'pixelscreensize': 'pixelscreensize', 'screenagg': 'screenagg', 'folder2': 'folder2', 'camsource': 'camsource', 'cam': 'cam', 'camposx': 'camposx', 'camposy': 'camposy', 'camposz': 'camposz', 'camorientx': 'camorientx', 'camorienty': 'camorienty', 'camorientz': 'camorientz', 'camorientw': 'camorientw', 'camfocal': 'camfocal', 'camaperture': 'camaperture', 'camxres': 'camxres', 'folder0': 'folder0', 'delete': 'delete', 'scale': 'scale', 'createprunegroup': 'createprunegroup', 'prunegroup': 'prunegroup', 'createkeepgroup': 'createkeepgroup', 'keepgroup': 'keepgroup', 'outputscalefactor': 'outputscalefactor', 'scalefactorattrib': 'scalefactorattrib'}

    def __init__(self, node=None, ox_parent=None, node_name=None):
        self.ox_parent = ox_parent
        if node:
            self.node = node
        else:
            self.node = self.ox_parent.create_node(node_type_name=self.node_type, node_name=node_name)
        self.node_name = self.node.name()
        super().__init__(node=self.node)
        
        # parm vars:
        self.parm_folder1 = Parameter(parm=self.node.parm('folder1'))
        self.parm_group = Parameter(parm=self.node.parm('group'))
        self.parm_folder3 = Parameter(parm=self.node.parm('folder3'))
        self.parm_seed = Parameter(parm=self.node.parm('seed'))
        self.parm_seedattrib = Parameter(parm=self.node.parm('seedattrib'))
        self.parm_pointscaleattrib = Parameter(parm=self.node.parm('pointscaleattrib'))
        self.parm_curvewidthattrib = Parameter(parm=self.node.parm('curvewidthattrib'))
        self.parm_normscreensize = Parameter(parm=self.node.parm('normscreensize'))
        self.parm_pixelscreensize = Parameter(parm=self.node.parm('pixelscreensize'))
        self.parm_screenagg = Parameter(parm=self.node.parm('screenagg'))
        self.parm_folder2 = Parameter(parm=self.node.parm('folder2'))
        self.parm_cam = Parameter(parm=self.node.parm('cam'))
        self.parm_camposx = Parameter(parm=self.node.parm('camposx'))
        self.parm_camposy = Parameter(parm=self.node.parm('camposy'))
        self.parm_camposz = Parameter(parm=self.node.parm('camposz'))
        self.parm_camorientx = Parameter(parm=self.node.parm('camorientx'))
        self.parm_camorienty = Parameter(parm=self.node.parm('camorienty'))
        self.parm_camorientz = Parameter(parm=self.node.parm('camorientz'))
        self.parm_camorientw = Parameter(parm=self.node.parm('camorientw'))
        self.parm_camfocal = Parameter(parm=self.node.parm('camfocal'))
        self.parm_camaperture = Parameter(parm=self.node.parm('camaperture'))
        self.parm_camxres = Parameter(parm=self.node.parm('camxres'))
        self.parm_folder0 = Parameter(parm=self.node.parm('folder0'))
        self.parm_delete = Parameter(parm=self.node.parm('delete'))
        self.parm_scale = Parameter(parm=self.node.parm('scale'))
        self.parm_createprunegroup = Parameter(parm=self.node.parm('createprunegroup'))
        self.parm_prunegroup = Parameter(parm=self.node.parm('prunegroup'))
        self.parm_createkeepgroup = Parameter(parm=self.node.parm('createkeepgroup'))
        self.parm_keepgroup = Parameter(parm=self.node.parm('keepgroup'))
        self.parm_outputscalefactor = Parameter(parm=self.node.parm('outputscalefactor'))
        self.parm_scalefactorattrib = Parameter(parm=self.node.parm('scalefactorattrib'))

        
        # parm menu vars:
        self.parm_elemtype = ElemtypeMenu(parm=self.node.parm('elemtype'))
        self.parm_screensizeunit = ScreensizeunitMenu(parm=self.node.parm('screensizeunit'))
        self.parm_camsource = CamsourceMenu(parm=self.node.parm('camsource'))


        # input vars:
        self.input_sub_network_input__1 = 'Sub-Network Input #1'


# parm menu classes:
class ElemtypeMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_points = ("points", 0)
        self.menu_packed_primitives = ("packedprims", 1)
        self.menu_curves = ("curves", 2)


class ScreensizeunitMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_fraction_of_screen_width = ("normalized", 0)
        self.menu_pixels = ("pixels", 1)


class CamsourceMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_object_reference = ("objref", 0)
        self.menu_view_parameters = ("parms", 1)



