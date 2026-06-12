from fastapi import APIRouter
from typing import List
from ... import schemas
import random
import datetime

router = APIRouter()


@router.get("/mines", response_model=List[schemas.MineAnalytics])
def get_mine_analytics():
    """
    Get analytics and safety scores for all mines
    """
    mines_data = [
        {
            "mine_id": "korba_mine_1",
            "mine_name": "Korba Coalfield - Sector A",
            "safety_score": 87.5,
            "total_incidents": 12,
            "incidents_this_week": 0,
            "average_risk": 32.5,
            "badge": "Safe Star ⭐"
        },
        {
            "mine_id": "raigarh_mine_1",
            "mine_name": "Raigarh Open Pit Mine",
            "safety_score": 92.3,
            "total_incidents": 8,
            "incidents_this_week": 0,
            "average_risk": 28.1,
            "badge": "Safe Star ⭐"
        },
        {
            "mine_id": "durg_mine_1",
            "mine_name": "Durg Mining Complex",
            "safety_score": 78.9,
            "total_incidents": 18,
            "incidents_this_week": 1,
            "average_risk": 45.2,
            "badge": "Caution ⚠"
        },
        {
            "mine_id": "bilaspur_mine_1",
            "mine_name": "Bilaspur Coal Mine",
            "safety_score": 85.2,
            "total_incidents": 10,
            "incidents_this_week": 0,
            "average_risk": 35.8,
            "badge": "Safe Star ⭐"
        },
        {
            "mine_id": "janjgir_mine_1",
            "mine_name": "Janjgir-Champa Mining Site",
            "safety_score": 90.1,
            "total_incidents": 6,
            "incidents_this_week": 0,
            "average_risk": 29.3,
            "badge": "Safe Star ⭐"
        }
    ]
    
    return [schemas.MineAnalytics(**mine) for mine in mines_data]


@router.get("/trends", response_model=List[schemas.TrendData])
def get_trend_data(days: int = 30):
    """
    Get historical trend data showing rainfall vs incidents
    """
    trends = []
    base_date = datetime.datetime.now() - datetime.timedelta(days=days)
    
    for i in range(days):
        date = base_date + datetime.timedelta(days=i)
        rainfall = round(random.uniform(0, 60), 1)
        
        # Incidents correlate with high rainfall
        if rainfall > 40:
            incidents = random.randint(2, 5)
            avg_risk = round(random.uniform(60, 85), 1)
        elif rainfall > 25:
            incidents = random.randint(0, 2)
            avg_risk = round(random.uniform(40, 65), 1)
        else:
            incidents = random.randint(0, 1)
            avg_risk = round(random.uniform(20, 45), 1)
        
        trends.append(schemas.TrendData(
            date=date.strftime("%Y-%m-%d"),
            rainfall=rainfall,
            incidents=incidents,
            average_risk=avg_risk
        ))
    
    return trends


@router.get("/leaderboard")
def get_safety_leaderboard():
    """
    Get gamified safety leaderboard for mines
    """
    return {
        "leaderboard": [
            {
                "rank": 1,
                "mine_name": "Raigarh Open Pit Mine",
                "safety_score": 92.3,
                "badge": "🏆 Gold Star",
                "streak_days": 45,
                "achievement": "45 days incident-free!"
            },
            {
                "rank": 2,
                "mine_name": "Janjgir-Champa Mining Site",
                "safety_score": 90.1,
                "badge": "🥈 Silver Star",
                "streak_days": 38,
                "achievement": "Excellent safety record"
            },
            {
                "rank": 3,
                "mine_name": "Korba Coalfield - Sector A",
                "safety_score": 87.5,
                "badge": "🥉 Bronze Star",
                "streak_days": 30,
                "achievement": "Great progress!"
            },
            {
                "rank": 4,
                "mine_name": "Bilaspur Coal Mine",
                "safety_score": 85.2,
                "badge": "⭐ Rising Star",
                "streak_days": 25,
                "achievement": "Keep it up!"
            },
            {
                "rank": 5,
                "mine_name": "Durg Mining Complex",
                "safety_score": 78.9,
                "badge": "⚠ Needs Improvement",
                "streak_days": 12,
                "achievement": "Focus on safety protocols"
            }
        ],
        "motivational_message": "Congrats to Raigarh Open Pit Mine for 45 days incident-free! 🎉"
    }


@router.get("/risk-timeline/{mine_id}")
def get_24h_risk_timeline(mine_id: str):
    """
    Get 24-hour risk prediction timeline for a mine
    """
    timeline = []
    current_time = datetime.datetime.now()
    
    for hour in range(24):
        time = current_time + datetime.timedelta(hours=hour)
        
        # Simulate risk pattern (higher at night, after rain)
        base_risk = 30
        if 22 <= time.hour or time.hour <= 6:
            base_risk += 15  # Higher risk at night
        
        risk = base_risk + random.uniform(-10, 20)
        risk = max(0, min(100, risk))
        
        timeline.append({
            "hour": time.strftime("%H:00"),
            "timestamp": time.isoformat(),
            "risk_percentage": round(risk, 1),
            "risk_level": "high" if risk > 60 else "medium" if risk > 30 else "low"
        })
    
    return {
        "mine_id": mine_id,
        "timeline": timeline
    }
