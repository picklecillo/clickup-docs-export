from dataclasses import dataclass
from os import path


@dataclass(init=True)
class Page:
    id: str
    key: str

    file_path: str
    folder_path: str

    title: str
    title_slug: str
    content: str
    pages: dict

    @staticmethod
    def from_data(page_data: dict, parent_dir: str):
        title = page_data["name"] or "Untitled"
        title_slug = title.lower().replace(" ", "_")

        return Page(
            id=page_data["id"],
            key=f"{title_slug}_{page_data['id']}",
            folder_path=path.join(parent_dir, page_data["id"]),
            file_path=path.join(parent_dir, page_data["id"], page_data["id"]),
            title=title,
            title_slug=title_slug,
            content=page_data.get("content", ""),
            pages=page_data.get("pages", []),
        )
