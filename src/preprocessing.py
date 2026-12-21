
import logging
import pandas as pd


# Configure logging
logger = logging.getLogger(__name__)


# 1. Nominal categorical mappings
# These categories have no natural order.
CATEGORY_MAPPINGS = {
    "threat_type": [
        "APT",
        "Credential Stuffing",
        "DDoS",
        "Data Exfiltration",
        "Insider Threat",
        "Malware",
        "Phishing",
        "Ransomware",
        "Supply Chain Attack",
        "Zero-Day Exploit"
    ],

    "threat_actor_sophistication": [
        "High",
        "Low",
        "Medium",
        "Nation-State"
    ],

    "initial_access_vector": [
        "Drive-by Download",
        "Email / Spearphishing",
        "Physical / Insider",
        "Remote Service Exploit",
        "Supply Chain Compromise",
        "Trusted Relationship",
        "VPN / Remote Access",
        "Web Exploit"
    ],

    "org_sector": [
        "Education",
        "Energy & Utilities",
        "Finance & Banking",
        "Government & Defence",
        "Healthcare",
        "Manufacturing",
        "Retail & E-Commerce",
        "Technology"
    ],

    "soc_model": [
        "Hybrid",
        "In-House SOC",
        "MSSP",
        "No SOC"
    ]
}


# 2. Binary categorical mappings
# Yes = 1 and No = 0.
BINARY_MAPPINGS = {
    "is_targeted_attack": {"Yes": 1, "No": 0},
    "is_zero_day": {"Yes": 1, "No": 0},
    "lateral_movement_before_detection": {"Yes": 1, "No": 0},
    "data_staged_pre_detection": {"Yes": 1, "No": 0},
    "has_threat_hunting_team": {"Yes": 1, "No": 0},
    "siem_deployed": {"Yes": 1, "No": 0},
    "edr_deployed": {"Yes": 1, "No": 0},
    "ndr_deployed": {"Yes": 1, "No": 0},
    "ueba_deployed": {"Yes": 1, "No": 0},
    "soar_deployed": {"Yes": 1, "No": 0},
    "ot_ics_environment": {"Yes": 1, "No": 0}
}


# 3. Ordinal categorical mappings
# Categories are converted into their original numerical codes.
ORDINAL_MAPPINGS = {
    "org_size": {
        "Small": 1,
        "Medium": 2,
        "Large": 3,
        "Enterprise": 4
    },

    "soc_shift_coverage": {
        "No Coverage": 0,
        "8x5": 1,
        "12x5": 2,
        "24x7": 3
    },

    "targeted_asset_criticality": {
        "Low": 1,
        "Medium": 2,
        "High": 3,
        "Critical": 4
    },

    "network_segmentation_level": {
        "Low": 1,
        "Medium": 2,
        "High": 3
    }
}


def encode_simple_categories(input_data):
    """
    Convert binary and ordinal dropdown selections
    into the numerical values expected by the model.
    """

    try:
        # Encode binary categories
        for feature, mapping in BINARY_MAPPINGS.items():

            if feature not in input_data:
                raise ValueError(
                    f"Missing required input: {feature}"
                )

            selected_value = input_data.pop(feature)

            if selected_value not in mapping:
                raise ValueError(
                    f"Invalid value for {feature}: {selected_value}"
                )

            input_data[feature] = mapping[selected_value]

        # Encode ordinal categories
        for feature, mapping in ORDINAL_MAPPINGS.items():

            if feature not in input_data:
                raise ValueError(
                    f"Missing required input: {feature}"
                )

            selected_value = input_data.pop(feature)

            if selected_value not in mapping:
                raise ValueError(
                    f"Invalid value for {feature}: {selected_value}"
                )

            input_data[feature] = mapping[selected_value]

        return input_data

    except ValueError:
        raise

    except Exception as error:
        logger.exception("Error while encoding binary and ordinal categories")
        raise RuntimeError(
            "Failed to encode binary and ordinal categories."
        ) from error


def encode_categories(input_data):
    """
    Convert five nominal categorical selections into
    one-hot encoded columns expected by the model.
    """

    try:
        encoded_features = {}

        for category, options in CATEGORY_MAPPINGS.items():

            if category not in input_data:
                raise ValueError(
                    f"Missing required input: {category}"
                )

            selected_value = input_data.pop(category)

            if selected_value not in options:
                raise ValueError(
                    f"Invalid value for {category}: {selected_value}"
                )

            for option in options:
                column_name = f"{category}_{option}"

                encoded_features[column_name] = (
                    1 if selected_value == option else 0
                )

        return input_data | encoded_features

    except ValueError:
        raise

    except Exception as error:
        logger.exception("Error while encoding nominal categories")
        raise RuntimeError(
            "Failed to encode nominal categories."
        ) from error


def preprocess_input(input_data, feature_names):
    """
    Convert simplified API inputs into the 60 numerical
    features expected by the trained CatBoost model.
    """

    try:
        # Validate input data type
        if not isinstance(input_data, dict):
            raise TypeError(
                "Input data must be provided as a dictionary."
            )

        if not isinstance(feature_names, (list, tuple)):
            raise TypeError(
                "Feature names must be provided as a list or tuple."
            )

        # Work with a copy so the original input is not modified
        input_data = input_data.copy()

        # Convert binary and ordinal dropdown selections
        input_data = encode_simple_categories(input_data)

        # Convert nominal dropdown selections into one-hot features
        input_data = encode_categories(input_data)

        # Check whether any expected model features are missing
        missing_features = [
            feature for feature in feature_names
            if feature not in input_data
        ]

        if missing_features:
            raise ValueError(
                f"Missing required features: {missing_features}"
            )

        # Arrange features in the exact training order
        input_df = pd.DataFrame(
            [[input_data[feature] for feature in feature_names]],
            columns=feature_names
        )

        # Convert all feature values into numerical values
        input_df = input_df.apply(
            pd.to_numeric,
            errors="coerce"
        )

        # Check for missing or invalid numerical values
        if input_df.isna().any().any():
            raise ValueError(
                "Input features must contain valid numerical values."
            )

        # Check for infinite values
        if not input_df.map(
            lambda value: abs(value) != float("inf")
        ).all().all():
            raise ValueError(
                "Input features must contain finite values."
            )

        logger.info(
            "Input preprocessing completed successfully. Features: %d",
            len(feature_names)
        )

        return input_df

    except (ValueError, TypeError):
        raise

    except Exception as error:
        logger.exception("Unexpected error during input preprocessing")
        raise RuntimeError(
            "An unexpected error occurred during input preprocessing."
        ) from error
