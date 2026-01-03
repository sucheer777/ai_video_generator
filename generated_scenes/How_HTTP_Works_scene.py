
from manim import *
import json

# Load blueprint
with open('blueprints/How_HTTP_Works_blueprint.json', 'r') as f:
    blueprint = json.load(f)

class GeneratedScene(Scene):
    def construct(self):
        self.camera.background_color = "#1a1a1a"
        
        for scene_data in blueprint['storyboard']:
            self.render_scene(scene_data)
    
    def render_scene(self, scene_data):
        elements = []
        
        for elem in scene_data['element_list']:
            if elem['type'] == 'text':
                text = Text(
                    elem['content'],
                    font_size=elem.get('font_size', 24),
                    color=elem.get('color', '#FFFFFF')
                )
                pos = elem.get('position', 'center')
                if pos == 'top':
                    text.to_edge(UP)
                elif pos == 'bottom':
                    text.to_edge(DOWN)
                else:
                    text.move_to(ORIGIN)
                elements.append(text)
            
            elif elem['type'] == 'rectangle':
                box = Rectangle(
                    height=elem.get('height', 1.5),
                    width=elem.get('width', 2),
                    color=elem.get('color', '#4A90E2'),
                    fill_opacity=0.3
                )
                label = Text(elem.get('label', ''), font_size=24, color='#FFFFFF')
                label.move_to(box.get_center())
                group = VGroup(box, label)
                
                pos = elem.get('position', 'center')
                if pos == 'left':
                    group.shift(LEFT * 4)
                elif pos == 'right':
                    group.shift(RIGHT * 4)
                
                elements.append(group)
            
            elif elem['type'] == 'arrow':
                from_pos = elem.get('from_pos', 'left')
                to_pos = elem.get('to_pos', 'right')
                
                start = LEFT * 2.5 if from_pos == 'left' else RIGHT * 2.5
                end = RIGHT * 2.5 if to_pos == 'right' else LEFT * 2.5
                
                arrow = Arrow(start=start, end=end, color=elem.get('color', '#FFFF00'), buff=0.5)
                label = Text(elem.get('label', ''), font_size=20, color='#FFFFFF')
                label.next_to(arrow, UP)
                
                elements.append(VGroup(arrow, label))
        
        if elements:
            self.play(*[FadeIn(elem) for elem in elements])
            self.wait(scene_data['duration'] - 2)
            self.play(*[FadeOut(elem) for elem in elements])
