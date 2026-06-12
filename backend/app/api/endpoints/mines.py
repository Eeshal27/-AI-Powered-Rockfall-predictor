from fastapi import APIRouter, HTTPException
from typing import List
from ... import schemas

router = APIRouter()

# Chhattisgarh mine data
CHHATTISGARH_MINES = [
    {
        "id": "korba_mine_1",
        "name": "Korba Coalfield - Sector A",
        "district": "Korba",
        "latitude": 22.3595,
        "longitude": 82.7501,
        "total_sectors": 8,
        "active_workers": 450,
        "safety_score": 87.5
    },
    {
        "id": "raigarh_mine_1",
        "name": "Raigarh Open Pit Mine",
        "district": "Raigarh",
        "latitude": 21.8974,
        "longitude": 83.3950,
        "total_sectors": 6,
        "active_workers": 320,
        "safety_score": 92.3
    },
    {
        "id": "durg_mine_1",
        "name": "Durg Mining Complex",
        "district": "Durg",
        "latitude": 21.1905,
        "longitude": 81.2849,
        "total_sectors": 10,
        "active_workers": 580,
        "safety_score": 78.9
    },
    {
        "id": "bilaspur_mine_1",
        "name": "Bilaspur Coal Mine",
        "district": "Bilaspur",
        "latitude": 22.0797,
        "longitude": 82.1409,
        "total_sectors": 7,
        "active_workers": 410,
        "safety_score": 85.2
    },
    {
        "id": "janjgir_mine_1",
        "name": "Janjgir-Champa Mining Site",
        "district": "Janjgir-Champa",
        "latitude": 22.0161,
        "longitude": 82.5777,
        "total_sectors": 5,
        "active_workers": 290,
        "safety_score": 90.1
    }
]


@router.get("/locations", response_model=List[schemas.MineLocation])
def get_mine_locations():
    """Get all mine locations in Chhattisgarh"""
    return [schemas.MineLocation(**mine) for mine in CHHATTISGARH_MINES]


@router.get("/locations/{mine_id}", response_model=schemas.MineLocation)
def get_mine_by_id(mine_id: str):
    """Get specific mine details"""
    for mine in CHHATTISGARH_MINES:
        if mine["id"] == mine_id:
            return schemas.MineLocation(**mine)
    raise HTTPException(status_code=404, detail="Mine not found")


@router.get("/heatmap/{mine_id}", response_model=schemas.HeatmapData)
def get_mine_heatmap(mine_id: str):
    """
    Get heatmap data for a specific mine showing risk zones
    """
    # Generate risk zones based on mine
    mine = next((m for m in CHHATTISGARH_MINES if m["id"] == mine_id), None)
    
    if not mine:
        raise HTTPException(status_code=404, detail="Mine not found")
    
    # Generate risk zones around the mine location
    import random
    risk_zones = []
    
    # Create a grid of risk zones
    for i in range(-3, 4):
        for j in range(-3, 4):
            lat_offset = i * 0.01
            lng_offset = j * 0.01
            
            # Calculate risk based on distance from center
            distance = (i**2 + j**2) ** 0.5
            base_risk = max(0, 1 - (distance / 5))
            
            # Add some randomness
            risk = min(1.0, base_risk + random.uniform(-0.2, 0.2))
            
            risk_zones.append({
                "lat": mine["latitude"] + lat_offset,
                "lng": mine["longitude"] + lng_offset,
                "risk": round(risk, 2),
                "sector": f"Sector-{abs(i)}-{abs(j)}"
            })
    
    return schemas.HeatmapData(
        mine_id=mine_id,
        sector="all",
        risk_zones=risk_zones
    )


@router.get("/sensor-data/{mine_id}")
def get_live_sensor_data(mine_id: str):
    """
    Get simulated live sensor data for a mine
    """
    import random
    import datetime
    
    # Simulate realistic sensor data
    return {
        "mine_id": mine_id,
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "sensors": {
            "vibration": {
                "value": round(random.uniform(20, 85), 2),
                "unit": "mm/s",
                "status": "normal",
                "threshold": 80
            },
            "rainfall": {
                "value": round(random.uniform(0, 45), 2),
                "unit": "mm",
                "status": "normal",
                "threshold": 50
            },
            "seismic_activity": {
                "value": round(random.uniform(0.5, 3.5), 2),
                "unit": "Richter scale",
                "status": "normal",
                "threshold": 4.0
            },
            "slope_angle": {
                "value": round(random.uniform(30, 48), 1),
                "unit": "degrees",
                "status": "normal",
                "threshold": 50
            },
            "crack_width": {
                "value": round(random.uniform(0.1, 2.5), 2),
                "unit": "cm",
                "status": "normal",
                "threshold": 3.0
            },
            "groundwater_level": {
                "value": round(random.uniform(3, 8), 1),
                "unit": "meters",
                "status": "normal",
                "threshold": 2.0
            },
            "temperature": {
                "value": round(random.uniform(22, 35), 1),
                "unit": "°C",
                "status": "normal"
            },
            "humidity": {
                "value": round(random.uniform(45, 85), 1),
                "unit": "%",
                "status": "normal"
            }
        }
    }
