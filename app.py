from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController




class Voxel(Button):
    def __init__(self, position=(0, 0, 0), texture='current_texture'):
        super().__init__(
            parent=scene,
            position=position,
            model='cube',
            origin_y=0.5,
            texture=texture,
            color=color.white 
        )



app = Ursina()
player = FirstPersonController(camera_height=1.0, 
    gravity=0.2)
Sky()


window.fullscreen = True   
window.borderless = False 
mouse.visible = False    
mouse.locked = True


textures = ['grass.png', 'wood.png']
current_texture_index = 0
current_texture = textures[current_texture_index]

boxes = []

for i in range(10):
  for j in range(10):
    box = Voxel(position=(j, 0, i ), texture= current_texture)
    boxes.append(box)

def input(key):

    global current_texture, current_texture_index

    if key == 'right mouse down' or key == 'left mouse down':
        
        hit_info = raycast(camera.world_position, camera.forward, distance=100)

        if hit_info.hit:
            if key == 'right mouse down':
                new_position = hit_info.entity.position + hit_info.normal
                Voxel(position=new_position , texture=current_texture)
            
            if key == 'left mouse down':
                destroy(hit_info.entity)



    if key == 'k':
        player.position = (0, 1, 0)


    if key == 't':
        current_texture_index = (current_texture_index + 1) % len(textures)
        current_texture = textures[current_texture_index]
        print(f"Textura alterada para: {current_texture}")







app.run()