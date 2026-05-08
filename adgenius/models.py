from pydantic import BaseModel
from typing import List, Dict, Optional, Any
from datetime import datetime

class CreativeMetrics(BaseModel):
    creative_id: str
    ctr: float
    cvr: float
    play_rate_3s: float
    spend: float
    impressions: int
    clicks: int
    device: str
    audience_gender: str
    audience_age_range: str

class OptimizationTask(BaseModel):
    task_id: str
    creative_id: str
    account_id: str
    trigger_metric: str
    current_value: float
    threshold: float
    timestamp: datetime

class RootCauseResult(BaseModel):
    task_id: str
    root_cause_path: List[str]
    conclusion: str
    confidence: float

class CreativeBrief(BaseModel):
    original_creative_id: str
    new_approach: str
    target_audience: str
    required_formats: List[str]

class GeneratedCreative(BaseModel):
    brief: CreativeBrief
    variants: List[Dict[str, Any]]

class ABTestResult(BaseModel):
    winner_creative_id: str
    significant: bool
    lift: float
