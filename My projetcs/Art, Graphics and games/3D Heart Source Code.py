import pyglet 
from pyglet.graphics.shader import Shader, ShaderProgram
from pyglet.math import Mat4 , Vec3

window = pyglet.window.Window(1080,720)
window.set_location(200,100)

pyglet.gl.glEnable(pyglet.gl.GL_DEPTH_TEST)

###SHADERS
vertexSource = """
#version 330 core 

layout(location = 0) in vec3 vertex;
layout(location = 1) in vec4 color;
uniform mat4 vp; 
uniform mat4 rotationMat;

out vec4 v_color;
void main(){
    v_color = color;
    gl_Position = vp *rotationMat* vec4(vertex,1.0);
        }
"""
fragmentSource = """
#version 330 core

in vec4 v_color;
out vec4 fragColor;
void main(){
    fragColor = v_color;
    }
"""
vertexShader = Shader(vertexSource, "vertex")
fragmentShader = Shader(fragmentSource,"fragment")
program = ShaderProgram(vertexShader,fragmentShader)

###MATRICIES ( view and projection)
viewMat = Mat4.look_at(Vec3(5,0,1),Vec3(0,0,0),Vec3(0,0,1))
projectMat = Mat4.perspective_projection(1080/720,0.1,100)
vp = projectMat @ viewMat
program['vp'] = vp
#rotation
angle = 0
def update(dt):
    global angle
    rotationMat = Mat4.from_rotation(angle,Vec3(0,0,1))
    program['rotationMat'] = rotationMat
    angle += dt
pyglet.clock.schedule_interval(update , 1/60)

###GEOMETRY
#vertexList
vertexList = [
    # front (x = 0.4)
    (0.4, 0, 0.9),      # 0 - center front
    (0.4, -0.75, 1.2),  # 1
    (0.4, 0.75, 1.2),   # 2
    (0.4, 0.25, -0.3),  # 3
    (0.4, -0.25, -0.3), # 4
    (0.4, -1.0, 0.5),   # 5
    (0.4, 1.0, 0.5),    # 6
    (0.4, 0, 1.2),      # 7 - top front
    # back (x = -0.4)
    (-0.4, 0, 0.9),      # 8 - center back
    (-0.4, -0.75, 1.2),  # 9
    (-0.4, 0.75, 1.2),   # 10
    (-0.4, 0.25, -0.3),  # 11
    (-0.4, -0.25, -0.3), # 12
    (-0.4, -1.0, 0.5),   # 13
    (-0.4, 1.0, 0.5),    # 14
    (-0.4, 0, 1.2),      # 15 - top back
    # mid (x = 0.0)
    (0.0, 0, 0.85),      # 16 - center mid
    (0.0, -1.0, -0.3),   # 17
    (0.0, 1.0, -0.3),    # 18
    (0.0, -1.5, 0.5),    # 19 - wide left
    (0.0, 1.5, 0.5),     # 20 - wide right
    (0.0, -1.2, 1.2),    # 21 - left lobe
    (0.0, 1.2, 1.2),     # 22 - right lobe
    (0.0, -0.8, 1.8),    # 23 - left top
    (0.0, 0.8, 1.8),     # 24 - right top
    (0.0, -0.5, -0.6),   # 25 - left bottom
    (0.0, 0.5, -0.6),    # 26 - right bottom
    (0.0, 0, 1.5),       # 27 - top center
    (0.0, 0, -.95),     # 28 - BOTTOM TIP (NEW!)
]# Flatten the vertices list
vertices_flat = [coord for vertex in vertexList for coord in vertex]


#indexList
indexList = [
    # === FRONT FACE ===
    0, 7, 2,
    0, 2, 6,
    0, 6, 3,
    0, 3, 4,
    0, 4, 5,
    0, 5, 1,
    0, 1, 7,
    
    # === BACK FACE ===
    8, 10, 15,
    8, 14, 10,
    8, 11, 14,
    8, 12, 11,
    8, 13, 12,
    8, 9, 13,
    8, 15, 9,
    
    # === TOP LOBES ===
    # Right lobe (front to mid to back)
    7, 2, 22,
    7, 22, 27,
    22, 2, 6,
    22, 6, 20,
    22, 20, 24,
    27, 22, 24,
    15, 27, 24,
    15, 24, 10,
    10, 24, 22,
    10, 22, 14,
    14, 22, 20,
    
    # Left lobe (front to mid to back)
    7, 1, 21,
    7, 21, 27,
    21, 1, 5,
    21, 5, 19,
    21, 19, 23,
    27, 21, 23,
    15, 23, 27,
    15, 9, 23,
    9, 23, 21,
    9, 21, 13,
    13, 21, 19,
    
    # === CLOSE THE TOP GAPS ===
    # Right top closure - connecting front and back to peak
    2, 24, 22,  # front right to peak to mid
    10, 22, 24, # back right to mid to peak
    7, 24, 27,  # front top to peak to center
    15, 27, 24, # back top to center to peak
    2, 7, 24,   # front face to peak
    10, 24, 15, # back face to peak
    
    # Left top closure - connecting front and back to peak
    1, 21, 23,  # front left to mid to peak
    9, 23, 21,  # back left to peak to mid
    7, 27, 23,  # front top to center to peak
    15, 23, 27, # back top to peak to center
    1, 23, 7,   # front face to peak
    9, 15, 23,  # back face to peak
    
    # === MIDDLE SECTION (connecting to bottom) ===
    # Right side descent
    6, 3, 20,
    3, 18, 20,
    3, 4, 18,
    4, 26, 18,
    
    14, 20, 18,
    14, 18, 11,
    11, 18, 26,
    11, 26, 12,
    
    # Left side descent
    5, 4, 19,
    4, 17, 19,
    4, 3, 17,
    3, 25, 17,
    
    13, 19, 17,
    13, 17, 12,
    12, 17, 25,
    12, 25, 11,
    
    # === BOTTOM TIP CONNECTIONS ===
    # Connect bottom edges to tip
    # Front bottom
    3, 28, 25,
    3, 4, 28,
    4, 26, 28,
    26, 28, 25,
    
    # Back bottom
    11, 25, 28,
    11, 28, 12,
    12, 28, 26,
    
    # Mid bottom edges
    17, 25, 28,
    18, 28, 26,
    17, 28, 18,
]
colorList = [
    0.24, 0.02, 0.02, 1.0,
    0.28, 0.03, 0.03, 1.0,
    0.28, 0.03, 0.03, 1.0,
    0.14, 0.01, 0.01, 1.0,
    0.14, 0.01, 0.01, 1.0,
    0.32, 0.04, 0.04, 1.0,
    0.32, 0.04, 0.04, 1.0,
    0.58, 0.10, 0.10, 1.0,
    
    0.24, 0.02, 0.02, 1.0,
    0.28, 0.03, 0.03, 1.0,
    0.28, 0.03, 0.03, 1.0,
    0.14, 0.01, 0.01, 1.0,
    0.14, 0.01, 0.01, 1.0,
    0.32, 0.04, 0.04, 1.0,
    0.32, 0.04, 0.04, 1.0,
    0.58, 0.10, 0.10, 1.0,
    
    0.26, 0.02, 0.02, 1.0,
    0.22, 0.02, 0.02, 1.0,
    0.22, 0.02, 0.02, 1.0,
    0.36, 0.05, 0.05, 1.0,
    0.36, 0.05, 0.05, 1.0,
    0.72, 0.12, 0.12, 1.0,
    0.72, 0.12, 0.12, 1.0,
    0.92, 0.16, 0.16, 1.0,
    0.92, 0.16, 0.16, 1.0,
    0.20, 0.02, 0.02, 1.0,
    0.20, 0.02, 0.02, 1.0,
    1.0, 0.20, 0.20, 1.0,
    0.04, 0.00, 0.00, 1.0,
]
batch = pyglet.graphics.Batch()
program.vertex_list_indexed(29,pyglet.gl.GL_TRIANGLES,indexList,batch=batch,vertex = ('f',vertices_flat),color = ('f',colorList))

@window.event
def on_draw():
    window.clear() #dont forget this clear thing
    batch.draw() # dont forget brackets

pyglet.app.run()