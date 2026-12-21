
import logging
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from src.predict import predict_detection_time


# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


app = FastAPI(
    title="Cyber Threat Detection Delay Prediction API",
    description=(
        "API for estimating cyber threat detection delay "
        "using threat characteristics and organisational security data."
    ),
    version="1.0.0"
)


# Pydantic input schema
class PredictionInput(BaseModel):

    # Threat characteristics
    is_targeted_attack: Literal["Yes", "No"]
    is_zero_day: Literal["Yes", "No"]

    stealth_score: float = Field(ge=1, le=10)
    threat_intel_feed_count: int = Field(ge=0)

    threat_type: Literal[
        "APT", "Credential Stuffing", "DDoS",
        "Data Exfiltration", "Insider Threat", "Malware",
        "Phishing", "Ransomware", "Supply Chain Attack",
        "Zero-Day Exploit"
    ]

    threat_actor_sophistication: Literal[
        "High", "Low", "Medium", "Nation-State"
    ]

    initial_access_vector: Literal[
        "Drive-by Download",
        "Email / Spearphishing",
        "Physical / Insider",
        "Remote Service Exploit",
        "Supply Chain Compromise",
        "Trusted Relationship",
        "VPN / Remote Access",
        "Web Exploit"
    ]

    lateral_movement_before_detection: Literal["Yes", "No"]
    data_staged_pre_detection: Literal["Yes", "No"]

    # Organisation characteristics
    org_size: Literal[
        "Small", "Medium", "Large", "Enterprise"
    ]

    org_sector: Literal[
        "Education",
        "Energy & Utilities",
        "Finance & Banking",
        "Government & Defence",
        "Healthcare",
        "Manufacturing",
        "Retail & E-Commerce",
        "Technology"
    ]

    soc_analyst_count: int = Field(ge=0)

    soc_shift_coverage: Literal[
        "No Coverage", "8x5", "12x5", "24x7"
    ]

    soc_model: Literal[
        "Hybrid", "In-House SOC", "MSSP", "No SOC"
    ]

    # Security infrastructure
    has_threat_hunting_team: Literal["Yes", "No"]
    siem_deployed: Literal["Yes", "No"]
    edr_deployed: Literal["Yes", "No"]
    ndr_deployed: Literal["Yes", "No"]
    ueba_deployed: Literal["Yes", "No"]
    soar_deployed: Literal["Yes", "No"]
    ot_ics_environment: Literal["Yes", "No"]

    targeted_asset_criticality: Literal[
        "Low", "Medium", "High", "Critical"
    ]

    network_segmentation_level: Literal[
        "Low", "Medium", "High"
    ]

    alert_fatigue_score: float = Field(ge=1, le=10)
    mean_daily_alerts: int = Field(ge=27, le=20000)

    endpoint_monitoring_coverage_pct: float = Field(ge=0, le=100)
    log_retention_days: int = Field(ge=7, le=365)

    similar_incidents_past_90d: int = Field(ge=0)
    days_since_last_pentest: int = Field(ge=0)
    patch_compliance_pct: float = Field(ge=0, le=100)
    prior_incidents_past_2yr: int = Field(ge=0)


# Prediction endpoint
@app.post("/predict")
def predict(input_data: PredictionInput):

    try:
        logger.info("Received prediction request")

        # Convert validated input into dictionary
        input_dict = input_data.model_dump()

        # Generate prediction
        predicted_hours = predict_detection_time(input_dict)

        # Convert hours into days
        predicted_days = predicted_hours / 24

        logger.info("Prediction completed successfully")

        return {
            "estimated_detection_delay_hours": round(
                predicted_hours, 2
            ),
            "estimated_detection_delay_days": round(
                predicted_days, 2
            )
        }

    except ValueError as error:
        logger.warning("Invalid prediction input: %s", error)

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except FileNotFoundError:
        logger.exception("Required model file was not found")

        raise HTTPException(
            status_code=500,
            detail="Prediction model file is unavailable."
        )

    except HTTPException:
        raise

    except Exception:
        logger.exception("Unexpected error during prediction")

        raise HTTPException(
            status_code=500,
            detail="An internal error occurred while generating the prediction."
        )
