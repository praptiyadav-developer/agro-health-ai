import pandas as pd
from datetime import datetime
import io


class PredictionHistory:
    def __init__(self):
        self.records = []

    def add_human_prediction(self, symptoms, result):
        self.records.append({
            "timestamp":  datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "type":       "Human",
            "input":      ", ".join(symptoms),
            "prediction": result.get("disease", "Unknown"),
            "confidence": f"{result.get('confidence', 0) * 100:.1f}%",
            "severity":   result.get("severity", "Unknown"),
        })

    def add_crop_prediction(self, filename, result):
        self.records.append({
            "timestamp":  datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "type":       "Crop",
            "input":      filename,
            "prediction": result.get("disease_name", "Unknown"),
            "confidence": f"{result.get('confidence', 0) * 100:.1f}%",
            "severity":   result.get("severity", "Unknown"),
        })

    def get_dataframe(self):
        if not self.records:
            return pd.DataFrame(columns=["timestamp","type","input","prediction","confidence","severity"])
        return pd.DataFrame(self.records)

    def to_csv_bytes(self):
        buf = io.StringIO()
        self.get_dataframe().to_csv(buf, index=False)
        return buf.getvalue().encode()

    def __len__(self):
        return len(self.records)
