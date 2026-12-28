from ox.base_objects.ox_node import OXNode
from ox.base_objects.parameter import Parameter
from ox.base_objects.menu import Menu
# node class version: 0.1


class PolyreduceNode(OXNode):
    node_type = 'polyreduce::2.0'
    parm_lookup_dict = {'group': 'group', 'reductiontarget': 'reductiontarget', 'target': 'target', 'percentage': 'percentage', 'finalcount': 'finalcount', 'reducepassedtarget': 'reducepassedtarget', 'qualitytolerance': 'qualitytolerance', 'outputgeo': 'outputgeo', 'originalpoints': 'originalpoints', 'preservequads': 'preservequads', 'equalizelengths': 'equalizelengths', 'stiffen': 'stiffen', 'boundaryweight': 'boundaryweight', 'vattribseamweight': 'vattribseamweight', 'seamattribs': 'seamattribs', 'features': 'features', 'hardfeaturepoints': 'hardfeaturepoints', 'hardfeatureedges': 'hardfeatureedges', 'softfeaturepoints': 'softfeaturepoints', 'softfeaturepointweight': 'softfeaturepointweight', 'softfeatureedges': 'softfeatureedges', 'softfeatureedgeweight': 'softfeatureedgeweight', 'retentioncontrol': 'retentioncontrol', 'useretainattrib': 'useretainattrib', 'retainattrib': 'retainattrib', 'retainattribweight': 'retainattribweight', 'viewbasedretentioncontrol': 'viewbasedretentioncontrol', 'silhouetteweight': 'silhouetteweight', 'usesilhouettefalloff': 'usesilhouettefalloff', 'silhouettefalloffdist': 'silhouettefalloffdist', 'frontfacingweight': 'frontfacingweight', 'usefrontfacingfalloff': 'usefrontfacingfalloff', 'frontfacingfalloffdist': 'frontfacingfalloffdist', 'experimental': 'experimental', 'decimationcontrol': 'decimationcontrol', 'controlattribs': 'controlattribs'}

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
        self.parm_reductiontarget = Parameter(parm=self.node.parm('reductiontarget'))
        self.parm_percentage = Parameter(parm=self.node.parm('percentage'))
        self.parm_finalcount = Parameter(parm=self.node.parm('finalcount'))
        self.parm_reducepassedtarget = Parameter(parm=self.node.parm('reducepassedtarget'))
        self.parm_qualitytolerance = Parameter(parm=self.node.parm('qualitytolerance'))
        self.parm_outputgeo = Parameter(parm=self.node.parm('outputgeo'))
        self.parm_originalpoints = Parameter(parm=self.node.parm('originalpoints'))
        self.parm_preservequads = Parameter(parm=self.node.parm('preservequads'))
        self.parm_equalizelengths = Parameter(parm=self.node.parm('equalizelengths'))
        self.parm_stiffen = Parameter(parm=self.node.parm('stiffen'))
        self.parm_boundaryweight = Parameter(parm=self.node.parm('boundaryweight'))
        self.parm_vattribseamweight = Parameter(parm=self.node.parm('vattribseamweight'))
        self.parm_seamattribs = Parameter(parm=self.node.parm('seamattribs'))
        self.parm_features = Parameter(parm=self.node.parm('features'))
        self.parm_hardfeaturepoints = Parameter(parm=self.node.parm('hardfeaturepoints'))
        self.parm_hardfeatureedges = Parameter(parm=self.node.parm('hardfeatureedges'))
        self.parm_softfeaturepoints = Parameter(parm=self.node.parm('softfeaturepoints'))
        self.parm_softfeaturepointweight = Parameter(parm=self.node.parm('softfeaturepointweight'))
        self.parm_softfeatureedges = Parameter(parm=self.node.parm('softfeatureedges'))
        self.parm_softfeatureedgeweight = Parameter(parm=self.node.parm('softfeatureedgeweight'))
        self.parm_retentioncontrol = Parameter(parm=self.node.parm('retentioncontrol'))
        self.parm_useretainattrib = Parameter(parm=self.node.parm('useretainattrib'))
        self.parm_retainattrib = Parameter(parm=self.node.parm('retainattrib'))
        self.parm_retainattribweight = Parameter(parm=self.node.parm('retainattribweight'))
        self.parm_viewbasedretentioncontrol = Parameter(parm=self.node.parm('viewbasedretentioncontrol'))
        self.parm_silhouetteweight = Parameter(parm=self.node.parm('silhouetteweight'))
        self.parm_usesilhouettefalloff = Parameter(parm=self.node.parm('usesilhouettefalloff'))
        self.parm_silhouettefalloffdist = Parameter(parm=self.node.parm('silhouettefalloffdist'))
        self.parm_frontfacingweight = Parameter(parm=self.node.parm('frontfacingweight'))
        self.parm_usefrontfacingfalloff = Parameter(parm=self.node.parm('usefrontfacingfalloff'))
        self.parm_frontfacingfalloffdist = Parameter(parm=self.node.parm('frontfacingfalloffdist'))
        self.parm_experimental = Parameter(parm=self.node.parm('experimental'))
        self.parm_decimationcontrol = Parameter(parm=self.node.parm('decimationcontrol'))
        self.parm_controlattribs = Parameter(parm=self.node.parm('controlattribs'))

        
        # parm menu vars:
        self.parm_target = TargetMenu(parm=self.node.parm('target'))


        # input vars:
        self.input_geometry_to_reduce = 'Geometry to Reduce'
        self.input_rest_geometry = 'Rest Geometry'
        self.input_view_geometry = 'View Geometry'


# parm menu classes:
class TargetMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_percentage_of_input_polygon_count = ("poly_percent", 0)
        self.menu_percentage_of_input_point_count = ("pt_percent", 1)
        self.menu_output_polygon_count = ("poly_count", 2)
        self.menu_output_point_count = ("pt_count", 3)



