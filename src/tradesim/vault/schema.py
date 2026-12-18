from dataclasses import dataclass
from pathlib import Path


@dataclass
class StrategyNote:
    path: Path
    frontmatter: dict
    body: str

    @property
    def id(self):
        return self.frontmatter.get("id")

    @property
    def name(self):
        return self.frontmatter.get("name")

    @property
    def status(self):
        return self.frontmatter.get("status")

    @property
    def style(self):
        return self.frontmatter.get("style")

    @property
    def timeframe(self):
        return self.frontmatter.get("timeframe")

    @property
    def code(self):
        return self.frontmatter.get("code")

    @property
    def params(self):
        return self.frontmatter.get("params") or {}

    @property
    def tags(self):
        return self.frontmatter.get("tags") or []

    @property
    def sources(self):
        return self.frontmatter.get("sources") or []

    @property
    def last_tested(self):
        return self.frontmatter.get("last_tested")
