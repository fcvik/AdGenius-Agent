from adgenius.models import CreativeMetrics

async def fetch_realtime_metrics():
    return [
        CreativeMetrics(
            creative_id="cr_001", ctr=0.015, cvr=0.05,
            play_rate_3s=0.23, spend=1200.0, impressions=50000,
            clicks=750, device="iOS", audience_gender="female",
            audience_age_range="25-30"
        ),
        CreativeMetrics(
            creative_id="cr_002", ctr=0.022, cvr=0.07,
            play_rate_3s=0.31, spend=800.0, impressions=40000,
            clicks=880, device="Android", audience_gender="male",
            audience_age_range="31-35"
        ),
    ]

async def fetch_breakdown_data(creative_id: str):
    return {
        "by_device": {"iOS": {"ctr": 0.009}, "Android": {"ctr": 0.026}},
        "by_audience": {
            "iOS_female_25_30": {"ctr": 0.007, "play_rate_3s": 0.15},
            "iOS_female_31_35": {"ctr": 0.018, "play_rate_3s": 0.29}
        },
        "historical_top_elements": ["原生测评", "真实用户证言", "产品使用场景"],
        "current_creative_elements": ["硬促销口播", "价格展示", "品牌logo动画"]
    }
