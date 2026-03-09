from __future__ import annotations

import ast
from dataclasses import dataclass


@dataclass
class FileInsights:
    path: str
    functions: list[str]
    classes: list[str]
    api_routes: list[str]
    db_touchpoints: list[str]
    imports: list[str]


DB_KEYWORDS = {"sqlalchemy", "session", "database", "cursor", "engine", "commit", "execute"}
ROUTE_DECORATORS = {"get", "post", "put", "delete", "patch"}


class CodeAnalyzer:
    def analyze(self, path: str, content: str) -> FileInsights:
        try:
            tree = ast.parse(content)
        except SyntaxError:
            return FileInsights(path=path, functions=[], classes=[], api_routes=[], db_touchpoints=[], imports=[])

        functions: list[str] = []
        classes: list[str] = []
        routes: list[str] = []
        db_touchpoints: list[str] = []
        imports: list[str] = []

        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                functions.append(node.name)
                for deco in node.decorator_list:
                    attr = getattr(deco, "attr", None)
                    if attr is None and hasattr(deco, "func"):
                        attr = getattr(deco.func, "attr", None)
                    if attr in ROUTE_DECORATORS:
                        routes.append(node.name)
            elif isinstance(node, ast.ClassDef):
                classes.append(node.name)
            elif isinstance(node, ast.Import):
                imports.extend(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports.append(node.module)
            elif isinstance(node, ast.Attribute):
                if node.attr in DB_KEYWORDS:
                    db_touchpoints.append(node.attr)
            elif isinstance(node, ast.Name):
                if node.id in DB_KEYWORDS:
                    db_touchpoints.append(node.id)

        return FileInsights(
            path=path,
            functions=sorted(set(functions)),
            classes=sorted(set(classes)),
            api_routes=sorted(set(routes)),
            db_touchpoints=sorted(set(db_touchpoints)),
            imports=sorted(set(imports)),
        )

    def impacted_components(self, files: list[dict[str, str]], changed_files: list[str]) -> list[str]:
        impacted: set[str] = set()
        for item in files:
            path = item["path"]
            if path in changed_files or any(dep in path for dep in changed_files):
                impacted.add(path)
        return sorted(impacted or changed_files)
