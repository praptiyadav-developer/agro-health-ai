import numpy as np
from PIL import Image
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import pandas as pd

DISEASE_DB = {
    "Healthy": {
        "name": "Healthy Leaf",
        "crop": "General",
        "severity": "None",
        "description": "The leaf shows no visible signs of disease, pest damage, or nutrient stress. Vibrant green pigmentation with uniform texture.",
        "symptoms": "Uniform green colouration, firm leaf structure, no lesions or spots.",
        "treatment": ["Maintain current fertilisation and watering schedule.", "Perform routine monitoring on neighbouring plants.", "Ensure crop rotation to prevent future soil-borne pathogens."],
        "prevention": "Maintain balanced nutrition, adequate spacing, and regular monitoring."
    },
   
    "Rust": {
        "name": "Leaf Rust (Puccinia spp.)",
        "crop": "Wheat / Corn / Soybean",
        "severity": "High",
        "description": "A fungal infection caused by Puccinia species spreading via airborne spores in damp, warm conditions.",
        "symptoms": "Brownish-orange powdery pustules on upper/lower leaf surface resembling rust deposits.",
        "treatment": [
            "Remove and burn infected leaves immediately to prevent spore dispersal.",
            "Apply copper-based fungicides or sulfur sprays as foliar treatment.",
            "Improve plant spacing to enhance airflow and reduce leaf humidity.",
            "Use triazole-group systemic fungicides (tebuconazole) for severe cases."
        ],
        "prevention": "Plant rust-resistant varieties. Monitor fields from early season. Avoid overhead irrigation."
    },
    
    "Powdery Mildew": {
        "name": "Powdery Mildew (Erysiphe spp.)",
        "crop": "Cucumber / Squash / Grape",
        "severity": "Moderate",
        "description": "A fungal disease thriving in high humidity and moderate temperatures, forming a white powdery coating.",
        "symptoms": "White-to-light-grey powdery patches on leaf surface; leaves may curl, yellow, and drop.",
        "treatment": [
            "Spray organic neem oil extract directly on affected patches.",
            "Apply baking soda solution (1 tbsp + 1 tsp liquid soap per litre water).",
            "Avoid overhead irrigation — water at soil level only.",
            "Apply potassium bicarbonate fungicide in severe outbreaks."
        ],
        "prevention": "Improve air circulation by pruning. Choose mildew-resistant cultivars. Avoid excess nitrogen."
    },
   
    "Blight / Leaf Spot": {
        "name": "Leaf Spot / Blight (Alternaria / Septoria)",
        "crop": "Tomato / Potato / Pepper",
        "severity": "High",
        "description": "Caused by Alternaria or Septoria pathogens overwintering in crop debris, spread by rain splash and irrigation.",
        "symptoms": "Yellowish-brown circular lesions with dark borders; leaves yellow and drop prematurely.",
        "treatment": [
            "Remove and destroy all diseased leaf debris around the plant base.",
            "Apply bio-fungicides containing Bacillus subtilis or copper oxychloride.",
            "Implement drip irrigation to keep leaf surfaces dry.",
            "Apply mancozeb or chlorothalonil as a preventive foliar spray."
        ],
        "prevention": "Rotate crops annually. Use certified disease-free seed. Mulch to prevent soil splash."
    },
}


LABEL_TO_KEY = {0: "Healthy", 1: "Rust", 2: "Powdery Mildew", 3: "Blight / Leaf Spot"}
TOTAL_CROP_DISEASES = 3   # excluding Healthy



def _generate_training_data(n_per_class: int = 500) -> pd.DataFrame:

    rng = np.random.default_rng(42)
    rows = []

    for _ in range(n_per_class):
    
        gr = rng.uniform(0.60, 0.92)
        sp = rng.uniform(0.00, 0.04)
        dc = rng.uniform(0.00, 0.05)
        hi = gr - sp - 0.5 * dc + rng.normal(0, 0.02)
        rows.append({"GreenRatio": gr, "SpotRatio": sp, "DiscoloredRatio": dc,
                     "HealthIndex": np.clip(hi, -1, 1), "label": 0})

    for _ in range(n_per_class):
      
        gr = rng.uniform(0.30, 0.60)
        sp = rng.uniform(0.18, 0.45)
        dc = rng.uniform(0.02, 0.10)
        hi = gr - sp - 0.5 * dc + rng.normal(0, 0.02)
        rows.append({"GreenRatio": gr, "SpotRatio": sp, "DiscoloredRatio": dc,
                     "HealthIndex": np.clip(hi, -1, 1), "label": 1})

    for _ in range(n_per_class):
        gr = rng.uniform(0.25, 0.55)
        sp = rng.uniform(0.00, 0.08)
        dc = rng.uniform(0.20, 0.50)
        hi = gr - sp - 0.5 * dc + rng.normal(0, 0.02)
        rows.append({"GreenRatio": gr, "SpotRatio": sp, "DiscoloredRatio": dc,
                     "HealthIndex": np.clip(hi, -1, 1), "label": 2})

    for _ in range(n_per_class):
      
        gr = rng.uniform(0.20, 0.50)
        sp = rng.uniform(0.05, 0.20)
        dc = rng.uniform(0.15, 0.40)
        hi = gr - sp - 0.5 * dc + rng.normal(0, 0.02)
        rows.append({"GreenRatio": gr, "SpotRatio": sp, "DiscoloredRatio": dc,
                     "HealthIndex": np.clip(hi, -1, 1), "label": 3})

    return pd.DataFrame(rows)


def segment_leaf(pil_img: Image.Image):
    """
    Pixel-level tissue segmentation using RGB channel ratios.

    Returns:
        metrics  (dict)  – GreenRatio, SpotRatio, DiscoloredRatio, HealthIndex, LeafCoverage
        overlay  (PIL)   – blended diagnostic image
        masks    (dict)  – boolean arrays for each tissue type
    """
    img_resized = pil_img.resize((300, 300))
    arr = np.array(img_resized.convert("RGB"), dtype=np.float32)

    R, G, B = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]
    total_rgb = R + G + B + 1e-5
    r_n = R / total_rgb
    g_n = G / total_rgb
    b_n = B / total_rgb
    is_bg = (total_rgb < 90) | (total_rgb > 720)
    is_leaf = ~is_bg

    is_green = is_leaf & (g_n > 0.36) & (g_n > r_n) & (g_n > b_n)

    is_spot = is_leaf & ~is_green & (r_n > 0.38) & (g_n > 0.26) & (b_n < 0.28)

   
    is_yellow = is_leaf & ~is_green & ~is_spot & (r_n > 0.36) & (g_n > 0.35) & (b_n < 0.29)

   
    is_mildew = is_leaf & ~is_green & ~is_spot & ~is_yellow \
                & (r_n > 0.31) & (g_n > 0.31) & (b_n > 0.31) & (total_rgb > 350)

    
    is_other = is_leaf & ~is_green & ~is_spot & ~is_yellow & ~is_mildew
    is_green  = is_green  | (is_other & (g_n > 0.33))
    is_yellow = is_yellow | (is_other & ~(g_n > 0.33))

    
    total_leaf = max(int(np.sum(is_leaf)), 1)
    green_ratio     = float(np.sum(is_green)  / total_leaf)
    spot_ratio      = float(np.sum(is_spot)   / total_leaf)
    yellow_ratio    = float(np.sum(is_yellow) / total_leaf)
    mildew_ratio    = float(np.sum(is_mildew) / total_leaf)
    discolored_ratio = yellow_ratio + mildew_ratio

    health_index = green_ratio - spot_ratio - 0.5 * yellow_ratio - 0.7 * mildew_ratio
    health_index = float(np.clip(health_index, -1.0, 1.0))
    leaf_coverage = float(np.sum(is_leaf) / (300 * 300))

    metrics = {
        "GreenRatio":      green_ratio,
        "SpotRatio":       spot_ratio,
        "DiscoloredRatio": discolored_ratio,
        "HealthIndex":     health_index,
        "MildewRatio":     mildew_ratio,
        "YellowRatio":     yellow_ratio,
        "LeafCoverage":    leaf_coverage,
    }

    mask_arr = np.copy(arr.astype(np.uint8))
    mask_arr[is_green]  = [0,   180,  80]    
    mask_arr[is_spot]   = [190,  55,  20]   
    mask_arr[is_yellow] = [230, 210,  25]    
    mask_arr[is_mildew] = [220, 220, 240]    
    mask_arr[is_bg]     = [18,   22,  34]   

    alpha = 0.58
    blended = (alpha * arr + (1 - alpha) * mask_arr).clip(0, 255).astype(np.uint8)
    overlay = Image.fromarray(blended)

    masks = {
        "green": is_green, "spot": is_spot,
        "yellow": is_yellow, "mildew": is_mildew, "bg": is_bg,
    }
    return metrics, overlay, masks



class CropDiseaseDetector:
    def __init__(self):
        self.disease_db = DISEASE_DB
        self.label_map  = LABEL_TO_KEY
        self.total_diseases = TOTAL_CROP_DISEASES
        self.model = None
        self.accuracy = 0.0
        self._train()

    def _train(self):
        df = _generate_training_data(n_per_class=500)
        X = df[["GreenRatio", "SpotRatio", "DiscoloredRatio", "HealthIndex"]].values
        y = df["label"].values
        Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42)
        self.model = RandomForestClassifier(
            n_estimators=200, max_depth=8, random_state=42, class_weight="balanced"
        )
        self.model.fit(Xtr, ytr)
        self.accuracy = float(self.model.score(Xte, yte))

    def predict(self, pil_img: Image.Image) -> dict:
        """
        Full pipeline: segment → extract features → classify → return rich result dict.
        """
        try:
            metrics, overlay, masks = segment_leaf(pil_img)

            # Feature vector
            X = np.array([[
                metrics["GreenRatio"],
                metrics["SpotRatio"],
                metrics["DiscoloredRatio"],
                metrics["HealthIndex"],
            ]])

            pred_label  = int(self.model.predict(X)[0])
            proba       = self.model.predict_proba(X)[0]
            disease_key = self.label_map[pred_label]
            info        = self.disease_db[disease_key]

            # Top-3
            top3_idx = np.argsort(proba)[::-1][:3]
            top3 = [
                {"disease": self.disease_db[self.label_map[i]]["name"],
                 "confidence": float(proba[i])}
                for i in top3_idx
            ]

            return {
                "disease_key":  disease_key,
                "disease_name": info["name"],
                "crop":         info["crop"],
                "severity":     info["severity"],
                "description":  info["description"],
                "symptoms":     info["symptoms"],
                "treatment":    info["treatment"],
                "prevention":   info["prevention"],
                "confidence":   float(proba[pred_label]),
                "top3":         top3,
                "is_healthy":   disease_key == "Healthy",
                "metrics":      metrics,
                "overlay":      overlay,
                "model_accuracy": self.accuracy,
            }
        except Exception as e:
            return {"error": str(e)}
