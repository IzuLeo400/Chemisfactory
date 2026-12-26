from constants import Constants
from scripts.exceptions.CustomErrors import InventoryManagementError
from scripts.ui_elements.inventory.uninteractable import unInteractable


class GoalInfo(unInteractable):
    def __init__(self, ui, tile_size=16):
        super().__init__("task_info", ui, None, tile_size, pose=(540, 20), is_open=True, draggable=False, border_color=((160, 160, 90)))
        self.goal = None
        self.last_top_border = self.top_border
        self.text = ui.text

    def render(self, surface, offset=(0,0)):
        if self.goal == None:
            raise InventoryManagementError()
        if self.goal.task != None:
            task_list = self.goal.task.items
            reward_list = self.goal.task.rewards
            #update border
            x = 150
            y = 12 + 8 #Title size + border 
            y += max(len(task_list), len(reward_list)) * 20
            self.border = (x//2)
            self.top_border = (y-x//2)
            if self.top_border != self.last_top_border:
                self.y += self.top_border - self.last_top_border 
            self.last_top_border = self.top_border
            super().render(surface)
            #render tasks and rewards
            pos = (self.x - self.border + 2, self.y - self.top_border + 4)
            self.text.render("Task;", surface, pos, size=2)
            if len(reward_list) > 0:
                self.text.render("Rewards;", surface, (pos[0] + x - 1 - self.text.text_length("Rewards;") * 2, pos[1]), size=2)
            
            for task_idx in range(len(task_list)):
                task_list[task_idx][0].render(surface, (pos[0], pos[1] + 16 + task_idx * 20))
                if task_list[task_idx][1] > task_list[task_idx][2]:
                    color = (130, 50, 50)
                else:
                    color = (50, 130, 50)
                self.text.box_render(f"{task_list[task_idx][2]}/{task_list[task_idx][1]}", surface, (pos[0] + 20, pos[1] + 16 + task_idx * 20), color=color, size=2)
            
            for reward_idx in range(len(reward_list)):
                reward_list[reward_idx][0].render(surface, (pos[0] + x - 28 - 17 * 2, pos[1] + 16 + reward_idx * 20), tilemap=False)
                self.text.render(str(reward_list[reward_idx][1]), surface, (pos[0] + x - 8 - 17 * 2, pos[1] + 18 + reward_idx * 20), size=2)
        else:
            x = self.text.text_length("VICTORY (for now)") * 2 + 8
            y = 12 + 8 #Title size + border 
            self.border = (x//2)
            self.top_border = (y-x//2)
            if self.top_border != self.last_top_border:
                self.y += self.top_border - self.last_top_border 
            self.last_top_border = self.top_border
            super().render(surface)
            pos = (self.x - self.border + 4, self.y - self.top_border + 4)
            self.text.render("VICTORY (for now)", surface, pos, size=2)
            
