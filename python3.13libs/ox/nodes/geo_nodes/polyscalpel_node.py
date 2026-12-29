from ox.base_objects.ox_node import OXNode
from ox.base_objects.parameter import Parameter
from ox.base_objects.menu import Menu
# node class version: 0.1


class PolyscalpelNode(OXNode):
    node_type = 'Labs::polyscalpel::1.0'
    parm_lookup_dict = {'fd_geometryinput': 'fd_geometryinput', 'inputgeotype': 'inputGeoType', 'cuttinggeotype': 'cuttingGeoType', 'useconnectivity': 'useConnectivity', 'bindtonearestsourceprim': 'bindToNearestSourcePrim', 'crosscutsurface': 'crossCutSurface', 'extractintersectionpoints': 'extractIntersectionPoints', 'crosscutdepth': 'crossCutDepth', 'sourcegroup': 'sourceGroup', 'cuttinggroup': 'cuttingGroup', 'fd_geometryoutput': 'fd_geometryoutput', 'surfaceoutput': 'surfaceOutput', 'surfacecuttingmethod': 'surfaceCuttingMethod', 'surfacecuttingmethod_dummy': 'surfaceCuttingMethod_Dummy', 'includesharededges': 'includeSharedEdges', 'preventincompleteslices': 'preventIncompleteSlices', 'sliceedgesnbgrpselection': 'sliceEdgesNBGrpSelection', 'cuspcutedges': 'cuspCutEdges', 'cuspcutpoints': 'cuspCutPoints', 'fd_toolprecision': 'fd_toolprecision', 'fd_polysplitprecision': 'fd_polysplitprecision', 'highprecisionmode': 'highPrecisionMode', 'pointcuthelp2': 'PointCutHelp2', 'edgecuthelp2': 'EdgeCutHelp2', 'surfacecuthelp2': 'SurfaceCutHelp2', 'highprecisionpolysplit': 'highPrecisionPolysplit', 'autoprecisioncorrection': 'autoPrecisionCorrection', 'autononplanarcorrection': 'autoNonPlanarCorrection', 'autoprecisioncorrectionlimit': 'autoPrecisionCorrectionLimit', 'fd_aspfeedback': 'fd_aspfeedback', 'messageautocorrection2': 'messageAutoCorrection2', 'messagehighprecisionmode2': 'messageHighPrecisionMode2', 'snapdist': 'snapDist', 'proxtoltgl': 'proxTolTgl', 'proxtol': 'proxtol', 'limitproxtol': 'LimitProxTol', 'fd_booleanprecision': 'fd_booleanprecision', 'lengththreshold': 'lengththreshold', 'nonplanartol': 'nonPlanarTol', 'pointsnapprecisionfactor': 'pointSnapPrecisionFactor', 'pointsnapprecisionfactorhp': 'pointSnapPrecisionFactorHP', 'cutprecisionfactor': 'cutPrecisionFactor', 'fd_groupsoutput': 'fd_groupsoutput', 'edgegrouptgl': 'edgeGroupTgl', 'prim_group_name': 'prim_Group_Name', 'avoidgroupingincompleteautoslices': 'avoidGroupingIncompleteAutoSlices', 'pointgroup_tgl': 'pointGroup_Tgl', 'pointgroup_group': 'pointGroup_Group', 'snapped_tgl': 'snapped_Tgl', 'snapped_group': 'snapped_Group', 'center_tgl': 'center_Tgl', 'center_group': 'center_Group', 'filteredgegroups': 'filterEdgeGroups', 'fd_cleanup': 'fd_cleanup', 'sortbyconnectivityid': 'sortByConnectivityID', 'sortbyvertexorder': 'sortByVertexOrder', 'recomputenormals': 'recomputeNormals', 'fd_normals': 'fd_normals', 'normaltype': 'normalType', 'cuspangle': 'cuspangle', 'method': 'method', 'fd_visualfeedbackperformance': 'fd_visualfeedbackperformance', 'meshconnectionid_tgl': 'meshConnectionID_Tgl', 'inputconnectionid_attrib': 'inputConnectionID_Attrib', 'outputconnectivity': 'outputConnectivity', 'seed': 'seed', 'displaycuttingguide': 'displayCuttingGuide', 'docompile': 'doCompile'}

    def __init__(self, node=None, ox_parent=None, node_name=None):
        self.ox_parent = ox_parent
        if node:
            self.node = node
        else:
            self.node = self.ox_parent.create_node(node_type_name=self.node_type, node_name=node_name)
        self.node_name = self.node.name()
        super().__init__(node=self.node)
        
        # parm vars:
        self.parm_fd_geometryinput = Parameter(parm=self.node.parm('fd_geometryinput'))
        self.parm_useconnectivity = Parameter(parm=self.node.parm('useConnectivity'))
        self.parm_bindtonearestsourceprim = Parameter(parm=self.node.parm('bindToNearestSourcePrim'))
        self.parm_crosscutsurface = Parameter(parm=self.node.parm('crossCutSurface'))
        self.parm_extractintersectionpoints = Parameter(parm=self.node.parm('extractIntersectionPoints'))
        self.parm_crosscutdepth = Parameter(parm=self.node.parm('crossCutDepth'))
        self.parm_sourcegroup = Parameter(parm=self.node.parm('sourceGroup'))
        self.parm_cuttinggroup = Parameter(parm=self.node.parm('cuttingGroup'))
        self.parm_fd_geometryoutput = Parameter(parm=self.node.parm('fd_geometryoutput'))
        self.parm_includesharededges = Parameter(parm=self.node.parm('includeSharedEdges'))
        self.parm_preventincompleteslices = Parameter(parm=self.node.parm('preventIncompleteSlices'))
        self.parm_sliceedgesnbgrpselection = Parameter(parm=self.node.parm('sliceEdgesNBGrpSelection'))
        self.parm_cuspcutedges = Parameter(parm=self.node.parm('cuspCutEdges'))
        self.parm_cuspcutpoints = Parameter(parm=self.node.parm('cuspCutPoints'))
        self.parm_fd_toolprecision = Parameter(parm=self.node.parm('fd_toolprecision'))
        self.parm_fd_polysplitprecision = Parameter(parm=self.node.parm('fd_polysplitprecision'))
        self.parm_highprecisionmode = Parameter(parm=self.node.parm('highPrecisionMode'))
        self.parm_pointcuthelp2 = Parameter(parm=self.node.parm('PointCutHelp2'))
        self.parm_edgecuthelp2 = Parameter(parm=self.node.parm('EdgeCutHelp2'))
        self.parm_surfacecuthelp2 = Parameter(parm=self.node.parm('SurfaceCutHelp2'))
        self.parm_highprecisionpolysplit = Parameter(parm=self.node.parm('highPrecisionPolysplit'))
        self.parm_autoprecisioncorrection = Parameter(parm=self.node.parm('autoPrecisionCorrection'))
        self.parm_autononplanarcorrection = Parameter(parm=self.node.parm('autoNonPlanarCorrection'))
        self.parm_fd_aspfeedback = Parameter(parm=self.node.parm('fd_aspfeedback'))
        self.parm_messageautocorrection2 = Parameter(parm=self.node.parm('messageAutoCorrection2'))
        self.parm_messagehighprecisionmode2 = Parameter(parm=self.node.parm('messageHighPrecisionMode2'))
        self.parm_snapdist = Parameter(parm=self.node.parm('snapDist'))
        self.parm_proxtoltgl = Parameter(parm=self.node.parm('proxTolTgl'))
        self.parm_proxtol = Parameter(parm=self.node.parm('proxtol'))
        self.parm_limitproxtol = Parameter(parm=self.node.parm('LimitProxTol'))
        self.parm_fd_booleanprecision = Parameter(parm=self.node.parm('fd_booleanprecision'))
        self.parm_lengththreshold = Parameter(parm=self.node.parm('lengththreshold'))
        self.parm_nonplanartol = Parameter(parm=self.node.parm('nonPlanarTol'))
        self.parm_pointsnapprecisionfactor = Parameter(parm=self.node.parm('pointSnapPrecisionFactor'))
        self.parm_pointsnapprecisionfactorhp = Parameter(parm=self.node.parm('pointSnapPrecisionFactorHP'))
        self.parm_cutprecisionfactor = Parameter(parm=self.node.parm('cutPrecisionFactor'))
        self.parm_fd_groupsoutput = Parameter(parm=self.node.parm('fd_groupsoutput'))
        self.parm_edgegrouptgl = Parameter(parm=self.node.parm('edgeGroupTgl'))
        self.parm_prim_group_name = Parameter(parm=self.node.parm('prim_Group_Name'))
        self.parm_avoidgroupingincompleteautoslices = Parameter(parm=self.node.parm('avoidGroupingIncompleteAutoSlices'))
        self.parm_pointgroup_tgl = Parameter(parm=self.node.parm('pointGroup_Tgl'))
        self.parm_pointgroup_group = Parameter(parm=self.node.parm('pointGroup_Group'))
        self.parm_snapped_tgl = Parameter(parm=self.node.parm('snapped_Tgl'))
        self.parm_snapped_group = Parameter(parm=self.node.parm('snapped_Group'))
        self.parm_center_tgl = Parameter(parm=self.node.parm('center_Tgl'))
        self.parm_center_group = Parameter(parm=self.node.parm('center_Group'))
        self.parm_filteredgegroups = Parameter(parm=self.node.parm('filterEdgeGroups'))
        self.parm_fd_cleanup = Parameter(parm=self.node.parm('fd_cleanup'))
        self.parm_sortbyconnectivityid = Parameter(parm=self.node.parm('sortByConnectivityID'))
        self.parm_sortbyvertexorder = Parameter(parm=self.node.parm('sortByVertexOrder'))
        self.parm_recomputenormals = Parameter(parm=self.node.parm('recomputeNormals'))
        self.parm_fd_normals = Parameter(parm=self.node.parm('fd_normals'))
        self.parm_cuspangle = Parameter(parm=self.node.parm('cuspangle'))
        self.parm_fd_visualfeedbackperformance = Parameter(parm=self.node.parm('fd_visualfeedbackperformance'))
        self.parm_meshconnectionid_tgl = Parameter(parm=self.node.parm('meshConnectionID_Tgl'))
        self.parm_inputconnectionid_attrib = Parameter(parm=self.node.parm('inputConnectionID_Attrib'))
        self.parm_outputconnectivity = Parameter(parm=self.node.parm('outputConnectivity'))
        self.parm_seed = Parameter(parm=self.node.parm('seed'))
        self.parm_displaycuttingguide = Parameter(parm=self.node.parm('displayCuttingGuide'))
        self.parm_docompile = Parameter(parm=self.node.parm('doCompile'))

        
        # parm menu vars:
        self.parm_inputgeotype = InputgeotypeMenu(parm=self.node.parm('inputGeoType'))
        self.parm_cuttinggeotype = CuttinggeotypeMenu(parm=self.node.parm('cuttingGeoType'))
        self.parm_surfaceoutput = SurfaceoutputMenu(parm=self.node.parm('surfaceOutput'))
        self.parm_surfacecuttingmethod = SurfacecuttingmethodMenu(parm=self.node.parm('surfaceCuttingMethod'))
        self.parm_surfacecuttingmethod_dummy = SurfacecuttingmethodDummyMenu(parm=self.node.parm('surfaceCuttingMethod_Dummy'))
        self.parm_autoprecisioncorrectionlimit = AutoprecisioncorrectionlimitMenu(parm=self.node.parm('autoPrecisionCorrectionLimit'))
        self.parm_normaltype = NormaltypeMenu(parm=self.node.parm('normalType'))
        self.parm_method = MethodMenu(parm=self.node.parm('method'))


        # input vars:
        self.input_geometry_to_cut = 'Geometry to Cut'
        self.input_cutting_geometry = 'Cutting Geometry'


# parm menu classes:
class InputgeotypeMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_polylines = ("0", 0)
        self.menu_polygon_surfaces = ("1", 1)


class CuttinggeotypeMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_points = ("0", 0)
        self.menu_polylines = ("1", 1)
        self.menu_polygon_surfaces = ("2", 2)


class SurfaceoutputMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_points_on_edges = ("0", 0)
        self.menu_slice_surfaces = ("1", 1)


class SurfacecuttingmethodMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_poly_split_____slower___supports_snapping___scale_sensitive__ = ("0", 0)
        self.menu_boolean_shatter_____faster___avoid_coincident_inputs__ = ("1", 1)


class SurfacecuttingmethodDummyMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_poly_split_____slower___supports_snapping__ = ("0", 0)


class AutoprecisioncorrectionlimitMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_correct_upper_and_lower_limit = ("0", 0)
        self.menu_correct_upper_limit = ("1", 1)


class NormaltypeMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_points = ("typepoint", 0)
        self.menu_vertices = ("typevertex", 1)
        self.menu_primitives = ("typeprim", 2)


class MethodMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_each_vertex_equally = ("uniform", 0)
        self.menu_by_vertex_angle = ("angle", 1)
        self.menu_by_face_area = ("area", 2)



