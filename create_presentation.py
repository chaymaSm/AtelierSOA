from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

# Soft color palette
BACKGROUND_RGB = RGBColor(247, 246, 242)  # #f7f6f2
ACCENT_RGB = RGBColor(90, 126, 168)       # muted blue
SUBTLE_RGB = RGBColor(186, 201, 218)      # light desaturated blue
TEXT_RGB = RGBColor(45, 55, 72)           # dark slate


def apply_background(slide):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = BACKGROUND_RGB


def format_text_frame(text_frame, font_size=24, bold=False):
    text_frame.word_wrap = True
    for paragraph in text_frame.paragraphs:
        for run in paragraph.runs:
            run.font.name = "Calibri"
            run.font.size = Pt(font_size)
            run.font.bold = bold
            run.font.color.rgb = TEXT_RGB


def add_title_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    apply_background(slide)

    title = slide.shapes.title
    subtitle = slide.placeholders[1]

    title.text = "Projet Gestion de Stock"
    subtitle.text = "Tests & validation avec Jira Xray"

    format_text_frame(title.text_frame, font_size=48, bold=True)
    format_text_frame(subtitle.text_frame, font_size=24)


def add_bullet_slide(prs, title_text, bullets):
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    apply_background(slide)

    title = slide.shapes.title
    body = slide.shapes.placeholders[1].text_frame

    title.text = title_text
    format_text_frame(title.text_frame, font_size=36, bold=True)

    body.clear()
    for idx, bullet in enumerate(bullets):
        if idx == 0:
            p = body.paragraphs[0]
        else:
            p = body.add_paragraph()
        p.text = bullet
        p.level = 0
        for run in p.runs:
            run.font.name = "Calibri"
            run.font.size = Pt(24)
            run.font.color.rgb = TEXT_RGB


def _get_placeholder_by_idx(placeholders, idx):
    for placeholder in placeholders:
        if placeholder.placeholder_format.idx == idx:
            return placeholder
    raise KeyError(f"Placeholder with idx {idx} not found")


def add_split_bullet_slide(prs, title_text, left_heading, left_points, right_heading, right_points):
    slide = prs.slides.add_slide(prs.slide_layouts[4])  # Comparison layout
    apply_background(slide)

    slide.shapes.title.text = title_text
    format_text_frame(slide.shapes.title.text_frame, font_size=36, bold=True)

    left_placeholder = _get_placeholder_by_idx(slide.shapes.placeholders, 1)
    right_placeholder = _get_placeholder_by_idx(slide.shapes.placeholders, 3)

    left_frame = left_placeholder.text_frame
    left_frame.clear()
    left_frame.text = left_heading
    format_text_frame(left_frame, font_size=26, bold=True)
    for point in left_points:
        p = left_frame.add_paragraph()
        p.text = point
        p.level = 1
        for run in p.runs:
            run.font.name = "Calibri"
            run.font.size = Pt(22)
            run.font.color.rgb = TEXT_RGB

    right_frame = right_placeholder.text_frame
    right_frame.clear()
    right_frame.text = right_heading
    format_text_frame(right_frame, font_size=26, bold=True)
    for point in right_points:
        p = right_frame.add_paragraph()
        p.text = point
        p.level = 1
        for run in p.runs:
            run.font.name = "Calibri"
            run.font.size = Pt(22)
            run.font.color.rgb = TEXT_RGB


def add_table_slide(prs, title_text, table_data):
    slide = prs.slides.add_slide(prs.slide_layouts[4])  # Comparison layout
    apply_background(slide)

    slide.shapes.title.text = title_text
    format_text_frame(slide.shapes.title.text_frame, font_size=36, bold=True)

    # Left placeholder for narrative bullets
    left_placeholder = _get_placeholder_by_idx(slide.shapes.placeholders, 1)
    left_frame = left_placeholder.text_frame
    left_frame.clear()
    left_frame.text = "Faits marquants"
    format_text_frame(left_frame, font_size=26, bold=True)
    highlights = [
        "Couverture fonctionnelle centrée sur les flux critiques",
        "User stories reliées automatiquement aux cas de test",
        "Matrice de traçabilité maintenue dans Xray"
    ]
    for highlight in highlights:
        p = left_frame.add_paragraph()
        p.text = highlight
        p.level = 1
        for run in p.runs:
            run.font.name = "Calibri"
            run.font.size = Pt(22)
            run.font.color.rgb = TEXT_RGB

    rows = len(table_data)
    cols = len(table_data[0]) if rows else 0
    right_placeholder = _get_placeholder_by_idx(slide.shapes.placeholders, 4)
    right_placeholder.text = ""
    table_shape = slide.shapes.add_table(
        rows,
        cols,
        right_placeholder.left,
        right_placeholder.top,
        right_placeholder.width,
        right_placeholder.height,
    )
    table = table_shape.table

    for col in range(cols):
        table.columns[col].width = Inches(3.1)

    for row_idx, row_data in enumerate(table_data):
        for col_idx, cell_text in enumerate(row_data):
            cell = table.cell(row_idx, col_idx)
            cell.text = cell_text
            format_text_frame(cell.text_frame, font_size=20, bold=row_idx == 0)
            cell.fill.solid()
            if row_idx == 0:
                cell.fill.fore_color.rgb = SUBTLE_RGB
            else:
                cell.fill.fore_color.rgb = RGBColor(255, 255, 255)
            cell.margin_left = Inches(0.15)
            cell.margin_right = Inches(0.15)
            cell.margin_top = Inches(0.1)
            cell.margin_bottom = Inches(0.1)


def main():
    prs = Presentation()

    add_title_slide(prs)

    add_bullet_slide(
        prs,
        "Vue d'ensemble du projet",
        [
            "Mise en place d'une solution de gestion de stock pour un périmètre multi-entrepôts",
            "Objectif qualité : fiabiliser les flux d'approvisionnement et de distribution",
            "Pilotage de la validation via Jira Software et Xray Test Management"
        ]
    )

    add_split_bullet_slide(
        prs,
        "Approche Jira & Xray",
        "Jira",
        [
            "Backlog structuré par épics et user stories",
            "Critères d'acceptation détaillés et partagés",
            "Workflow adapté aux revues de story et validations"
        ],
        "Xray",
        [
            "Plan de test aligné sur les user stories",
            "Cas de test réutilisables (end-to-end & négatifs)",
            "Exécutions documentées avec pièces jointes et rapports"
        ]
    )

    add_bullet_slide(
        prs,
        "User stories clés",
        [
            "Gestion des réceptions fournisseur avec contrôle de conformité",
            "Allocation dynamique des stocks entre points de vente",
            "Inventaire tournant et recalcul des seuils de réapprovisionnement",
            "Notifications automatisées en cas de rupture critique"
        ]
    )

    add_bullet_slide(
        prs,
        "Processus de validation",
        [
            "Ateliers de refinement pour cadrer les critères de test",
            "Création collaborative des cas de test dans Xray",
            "Campagnes d'exécution par sprint avec suivi quotidien",
            "Sessions de démo et validation formelle avec les métiers"
        ]
    )

    add_table_slide(
        prs,
        "Couverture et résultats",
        [
            ("Type de test", "Couverture", "Observations"),
            ("Fonctionnel", "95% des user stories", "2 anomalies mineures corrigées"),
            ("Intégration", "Flux WMS & ERP", "Synchronisation temps réel validée"),
            ("Performance", "Scénarios pics de charge", "Temps de réponse < 2s"),
            ("Régression", "Cas critiques réutilisés", "Aucune régression détectée")
        ]
    )

    add_bullet_slide(
        prs,
        "Insights & recommandations",
        [
            "Industrialiser l'import automatique des jeux de données de test",
            "Renforcer le monitoring des erreurs d'intégration en production",
            "Poursuivre la capitalisation des scénarios de non-régression"
        ]
    )

    add_bullet_slide(
        prs,
        "Prochaines étapes",
        [
            "Déployer le suivi des indicateurs stock via dashboards Jira",
            "Former les équipes support à l'utilisation de Xray",
            "Planifier une itération d'amélioration continue post go-live"
        ]
    )

    output_path = "Gestion_de_Stock_Jira_Xray_Presentation.pptx"
    prs.save(output_path)
    print(f"Presentation generated: {output_path}")


if __name__ == "__main__":
    main()
