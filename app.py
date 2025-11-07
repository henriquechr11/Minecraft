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
    gravity=1)
Sky()


window.fullscreen = True   
window.borderless = False 
mouse.visible = False    
mouse.locked = True


textures = ['grass.png', 'wood.png']
current_texture_index = 0
current_texture = textures[current_texture_index]

boxes = []

def generate_island():
    global boxes, current_texture
    
    for box in boxes:
        destroy(box)
    
    boxes.clear()

    for i in range(10):
        for j in range(10):
            box = Voxel(position=(j, 0, i ), texture=current_texture)
            boxes.append(box)
    
    print("--- Ilha redefinida para 10x10. ---")

generate_island()

def input(key):

    global current_texture, current_texture_index

    if key == 'right mouse down' or key == 'left mouse down':
        
        hit_info = raycast(camera.world_position, camera.forward, distance=100)

        if hit_info.hit:
            if key == 'right mouse down':
                new_position = hit_info.entity.position + hit_info.normal
                Voxel(position=new_position , texture=current_texture)
            
            if key == 'left mouse down':
                if hit_info.entity in boxes:
                    boxes.remove(hit_info.entity) 
                destroy(hit_info.entity)


    if key == 't':
        current_texture_index = (current_texture_index + 1) % len(textures)
        current_texture = textures[current_texture_index]
        print(f"Textura alterada para: {current_texture}")  

    if key == 'r':
        generate_island()


def update():
    if player.y < -50:
        player.position = (0, 2, 0)
        print("Jogador caiu e foi teletransportado para a posição inicial.")

app.run()