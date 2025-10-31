
from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController




class Voxel(Button):
    def __init__(self, position=(0, 0, 0), texture='grass.png'):
        super().__init__(
            parent=scene,
            position=position,
            model='cube',
            origin_y=0.5,
            texture=texture,
            color=color.white # Cor base
        )

app = Ursina()
player = FirstPersonController()
Sky()


window.fullscreen = True   
window.borderless = False 
mouse.visible = False    
mouse.locked = True




boxes = []

for i in range(30):
  for j in range(30):
    box = Voxel(position=(j, 0, i ), texture='grass.png')
    boxes.append(box)

def input(key):
    if key == 'right mouse down' or key == 'left mouse down':
        
        hit_info = raycast(camera.world_position, camera.forward, distance=5)

        if hit_info.hit:
            if key == 'right mouse down':
                new_position = hit_info.entity.position + hit_info.normal
                Voxel(position=new_position)
            
            if key == 'left mouse down':
                destroy(hit_info.entity)


app.run()