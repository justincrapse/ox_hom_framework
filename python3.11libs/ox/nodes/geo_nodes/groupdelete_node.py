from ox.base_objects.ox_node import OXNode
from ox.base_objects.parameter import Parameter
from ox.base_objects.menu import Menu
# node class version: 0.1


class GroupdeleteNode(OXNode):
    node_type = 'groupdelete'
    parm_lookup_dict = {'deletions': 'deletions', 'removegrp': 'removegrp', 'selection_folder': 'selection_folder', 'selectiongroup': 'selectiongroup', 'selectiongrouptype': 'selectiongrouptype', 'enable1': 'enable1', 'grouptype1': 'grouptype1', 'group1': 'group1'}

    def __init__(self, node=None, ox_parent=None, node_name=None):
        self.ox_parent = ox_parent
        if node:
            self.node = node
        else:
            self.node = self.ox_parent.create_node(node_type_name=self.node_type, node_name=node_name)
        self.node_name = self.node.name()
        super().__init__(node=self.node)
        
        # parm vars:
        self.parm_deletions = Parameter(parm=self.node.parm('deletions'))
        self.parm_removegrp = Parameter(parm=self.node.parm('removegrp'))
        self.parm_selection_folder = Parameter(parm=self.node.parm('selection_folder'))
        self.parm_selectiongroup = Parameter(parm=self.node.parm('selectiongroup'))
        self.parm_enable1 = Parameter(parm=self.node.parm('enable1'))
        self.parm_group1 = Parameter(parm=self.node.parm('group1'))

        
        # parm menu vars:
        self.parm_selectiongrouptype = SelectiongrouptypeMenu(parm=self.node.parm('selectiongrouptype'))
        self.parm_grouptype1 = Grouptype1Menu(parm=self.node.parm('grouptype1'))


        # input vars:
        self.input_input_1 = 'Input 1'


# parm menu classes:
class SelectiongrouptypeMenu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_guess_from_group = ("guess", 0)
        self.menu_points = ("points", 1)
        self.menu_primitives = ("prims", 2)
        self.menu_edges = ("edges", 3)
        self.menu_vertices = ("vertices", 4)


class Grouptype1Menu(Menu):
    def __init__(self, parm):
        self.parm = parm
        super().__init__(parm=parm)
        self.menu_any = ("any", 0)
        self.menu_points = ("points", 1)
        self.menu_primitives = ("prims", 2)
        self.menu_edges = ("edges", 3)
        self.menu_vertices = ("vertices", 4)



