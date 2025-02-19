from dataclasses import dataclass


@dataclass(init=True)
class Page:
    id: str
    path: str
    title: str
    content: str
    pages: dict

    @staticmethod
    def from_data(page_data: dict, parent_dir: str):
        return Page(
            id=page_data["id"],
            path=f"{parent_dir}{page_data['id']}",
            title=page_data["name"] or "Untitled",
            content=page_data.get("content"),
            pages=page_data.get("pages"),
        )
