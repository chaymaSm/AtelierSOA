from pptx import Presentation

prs = Presentation()
for idx, layout in enumerate(prs.slide_layouts):
    print(f"layout {idx}: {layout.name}")
    for placeholder in layout.placeholders:
        fmt = placeholder.placeholder_format
        print(f"  placeholder idx={fmt.idx}, type={fmt.type}")
    print()
