from pptx import Presentation

prs = Presentation()
layout = prs.slide_layouts[4]
print(layout.name)
info = []
for placeholder in layout.placeholders:
    fmt = placeholder.placeholder_format
    info.append((fmt.idx, fmt.type, placeholder.shape_type))
print(info)
