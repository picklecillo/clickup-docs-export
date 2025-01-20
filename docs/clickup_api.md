# Clickup API (v3)

## Search docs

request:
```sh
api/v3/workspaces/<workspace_id>/docs
```

response
```json
{
    "docs": [
        {
            "id": "8chmjmv-31",
            "date_created": 1697125053729,
            "date_updated": 1700664011970,
            "name": "Engineering & Product Docs",
            "parent": {
                "id": "90110240058",
                "type": 4
            },
            "public": false,
            "workspace_id": 9011088027,
            "creator": 66812571,
            "deleted": false,
            "type": 1
        }
    ],
    "next_cursor": ""
}
```

## Get doc pages

request:
```

```

response:
```json
[
    {
        "id": "8chmjmv-51",
        "doc_id": "8chmjmv-31",
        "workspace_id": 9011088027,
        "name": "Meeting Notes",
        "date_created": 1697125054406,
        "date_updated": 1697125054406,
        "content": "  \n\n## 🤝 Attendees\n\n*   @mention\n*   *   \n\n## **🔗 Links**\n\n*   Meeting recording link\n*   *   \n\n  \n\n## Action Items\n\n_Create tasks from these action items by highlighting the text and selecting +Task from the pop-up context menu._\n\n*   @mention \\[action\\]\n*   *   \n\n  \n\n## Agenda Items & Notes\n\n*   *   *",
        "creator_id": 66812571,
        "deleted": false,
        "archived": false,
        "cover": {
            "position": {
                "x": 0,
                "y": 62993921
            }
        },
        "protected": false,
        "presentation_details": {
            "font": "sans",
            "line_height": 1.5,
            "page_width": 45,
            "show_author_header": false,
            "show_contributor_header": false,
            "show_cover_header": false,
            "show_date_header": false,
            "show_page_outline": true,
            "show_sub_pages": true,
            "sub_page_size": "table",
            "show_sub_title_header": false,
            "show_title_icon_header": true,
            "font_size": 1
        }
    },
    {
        "id": "8chmjmv-71",
        "doc_id": "8chmjmv-31",
        "workspace_id": 9011088027,
        "name": "Team Wiki",
        "date_created": 1697125054407,
        "date_updated": 1697125054407,
        "content": "  \n\n## Mission\n\n> \\[Add your team's mission here\\]\n\n  \n\n## Meet the Team\n\n![](https://t14334697.p.clickup-attachments.com/t14334697/280faec6-3a09-42f3-94e0-ee73b5492dd4/image.png)\n\n  \n\n**Name**\n\nRole\n\n![](https://t14334697.p.clickup-attachments.com/t14334697/a121ddca-596b-492a-ac50-afd263a7e0e9/image.png)\n\n  \n\n**Name**\n\nRole\n\n![](https://t14334697.p.clickup-attachments.com/t14334697/c796bf93-9c0d-472a-ba00-0dcd79f42dbc/image.png)\n\n  \n\n**Name**\n\nRole\n\n  \n\n## Resources\n\n*   *   *   \n\n  \n\n## Contact\n\n*   Request Form\n*   #\\[slack channel\\]",
        "creator_id": 66812571,
        "deleted": false,
        "archived": false,
        "cover": {
            "position": {
                "x": 0,
                "y": 42882562
            }
        },
        "protected": false,
        "presentation_details": {
            "font": "sans",
            "line_height": 1.5,
            "page_width": 45,
            "show_author_header": false,
            "show_contributor_header": false,
            "show_cover_header": false,
            "show_date_header": false,
            "show_page_outline": true,
            "show_sub_pages": true,
            "sub_page_size": "table",
            "show_sub_title_header": false,
            "show_title_icon_header": true,
            "font_size": 1
        },
        "pages": [
            {
                "id": "8chmjmv-91",
                "doc_id": "8chmjmv-31",
                "parent_page_id": "8chmjmv-71",
                "workspace_id": 9011088027,
                "name": "Algo algo",
                "date_created": 1700662580404,
                "date_updated": 1700664011970,
                "content": "## subtitulo\n\nlorem\n\n  \n\n  \n\n  \n\nexport/\n\n[toc.md](http://toc.md)\n\n  \n\nteam\\_wiki/\n\n[index.md](http://index.md)\n\nalgo\\_algo.md\n\n  \n\n  \n\n  \n\n- [ ]     Crear repo base de extension chrome\n- [ ]     investigar api vs scraper (.md en el repo)\n- [ ]     definir mvp0 (.md en el repo)",
                "creator_id": 66812571,
                "deleted": false,
                "date_edited": 1700664011970,
                "edited_by": 66812571,
                "archived": false,
                "protected": false,
                "presentation_details": {
                    "show_contributor_header": false
                }
            }
        ]
    }
]
```
