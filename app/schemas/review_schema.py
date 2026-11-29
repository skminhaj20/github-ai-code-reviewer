from pydantic import BaseModel
from typing import Optional, List, Literal


class ReviewFinding(BaseModel):
    severity: Literal["CRITICAL", "HIGH", "MEDIUM", "LOW"]
    category: Literal["BUG", "SECURITY", "PERFORMANCE", "CODE_QUALITY"]
    file: str
    line: Optional[int] = None
    issue: str
    explanation: str
    suggested_fix: str


class CodeReview(BaseModel):
    summary: str
    findings: List[ReviewFinding]