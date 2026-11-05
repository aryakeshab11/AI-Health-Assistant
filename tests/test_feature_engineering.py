import unittest

from backend.ml.feature_engineering import engineer_descriptive_features
from backend.ml.feature_schema import AGENT_FEATURE_SCHEMAS, SUNA_HEART_HEALTH_SCHEMA, TUNA_DIABETES_SCHEMA


class DescriptiveFeatureTests(unittest.TestCase):
    def test_age_bands_require_explicit_reviewed_cutpoints(self):
        self.assertEqual(
            engineer_descriptive_features({"age_years": 40}, approved_age_cutpoints=(18, 45, 65)),
            {"age_years": 40.0, "age_band_index": 1},
        )
        self.assertEqual(
            engineer_descriptive_features({"age_years": 40}),
            {"age_years": 40.0},
        )

    def test_lab_values_require_allowlisted_name_and_unit_and_are_not_interpreted(self):
        result = engineer_descriptive_features(
            {"labs": {"hba1c": {"value": 5.7, "unit": "%"}}},
            approved_lab_units={"hba1c": ["%"]},
        )
        self.assertEqual(result, {"lab_hba1c_value": 5.7, "lab_hba1c_unit": "%"})

    def test_unit_normalization_preserves_symbols_and_normalizes_case(self):
        result = engineer_descriptive_features(
            {"labs": {"fasting glucose": {"value": 100, "unit": " MG/DL "}}},
            approved_lab_units={"fasting_glucose": ["mg/dL"]},
        )
        self.assertEqual(result["lab_fasting_glucose_unit"], "mg/dl")

    def test_rejects_unapproved_lab_and_unit(self):
        with self.assertRaises(ValueError):
            engineer_descriptive_features(
                {"labs": {"glucose": {"value": 100, "unit": "mg/dL"}}},
                approved_lab_units={"hba1c": ["%"]},
            )

    def test_symptom_combinations_are_explicit_and_descriptive(self):
        result = engineer_descriptive_features(
            {"symptoms": ["fatigue", "thirst"]},
            approved_symptoms=["fatigue", "thirst", "nausea"],
            approved_symptom_combinations=[("fatigue", "thirst")],
        )
        self.assertEqual(result["symptom_combo_fatigue_and_thirst"], 1)
        self.assertEqual(result["symptom_nausea"], 0)

    def test_rejects_unapproved_symptoms_and_invalid_cutpoints(self):
        with self.assertRaises(ValueError):
            engineer_descriptive_features({"symptoms": ["unknown"]}, approved_symptoms=["fatigue"])
        with self.assertRaises(ValueError):
            engineer_descriptive_features({"age_years": 20}, approved_age_cutpoints=(65, 18))

    def test_agent_schemas_are_proposals_without_clinical_cutoffs(self):
        self.assertEqual(set(AGENT_FEATURE_SCHEMAS), {"tuna", "suna"})
        for schema in (TUNA_DIABETES_SCHEMA, SUNA_HEART_HEALTH_SCHEMA):
            self.assertEqual(schema["approval_status"], "proposed_not_clinically_approved")
            self.assertIsNone(schema["age_cutpoints"])
            self.assertEqual(schema["symptom_combinations"], ())


if __name__ == "__main__":
    unittest.main()
