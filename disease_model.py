
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
import warnings
warnings.filterwarnings('ignore')

DISEASE_INFO = {
    "Influenza (Flu)": {
        "description": "A contagious respiratory illness caused by influenza viruses that infect the nose, throat, and lungs.",
        "precautions": ["Get annual flu vaccine", "Wash hands frequently with soap", "Avoid close contact with sick people", "Stay home when symptomatic"],
        "recommendations": "Rest and stay well hydrated. Over-the-counter fever reducers can help. See a doctor if symptoms worsen or last beyond a week.",
        "severity": "Moderate"
    },
    "Common Cold": {
        "description": "A mild viral infection of the upper respiratory tract, usually caused by rhinoviruses.",
        "precautions": ["Wash hands regularly", "Avoid touching your face", "Maintain good personal hygiene", "Support immunity with vitamin C"],
        "recommendations": "Rest, fluids, and OTC symptom relief. Most colds resolve on their own within 7–10 days.",
        "severity": "Mild"
    },
    "Dengue Fever": {
        "description": "A mosquito-borne viral disease causing high fever, severe joint pain, and rash.",
        "precautions": ["Use mosquito repellent consistently", "Wear protective long-sleeved clothing", "Eliminate standing water near you", "Use bed nets at night"],
        "recommendations": "Seek immediate medical attention. Stay hydrated. Avoid aspirin and ibuprofen — they worsen bleeding risk.",
        "severity": "High"
    },
    "Malaria": {
        "description": "A life-threatening parasitic disease transmitted by Anopheles mosquitoes, requiring urgent treatment.",
        "precautions": ["Take prescribed antimalarial prophylaxis", "Use insecticide-treated bed nets", "Apply DEET-based repellents", "Wear long sleeves after dusk"],
        "recommendations": "Immediate medical treatment with antimalarials is essential. Do not delay — malaria can become fatal quickly.",
        "severity": "High"
    },
    "Typhoid Fever": {
        "description": "A bacterial infection caused by Salmonella typhi, typically spread through contaminated food or water.",
        "precautions": ["Drink only purified or boiled water", "Eat thoroughly cooked food only", "Get the typhoid vaccine before travel", "Practice strict hand hygiene"],
        "recommendations": "Requires antibiotic treatment. See a doctor immediately. Maintain hydration and avoid solid food until fever breaks.",
        "severity": "High"
    },
    "Diabetes": {
        "description": "A chronic metabolic condition that affects how your body regulates blood glucose.",
        "precautions": ["Monitor blood glucose regularly", "Follow a balanced, low-glycaemic diet", "Exercise for at least 30 minutes daily", "Avoid processed sugars"],
        "recommendations": "Regular medical monitoring is essential. Medication and insulin as prescribed. Lifestyle changes are equally important.",
        "severity": "Moderate"
    },
    "Hypertension": {
        "description": "Persistently elevated blood pressure that significantly increases the risk of heart disease and stroke.",
        "precautions": ["Reduce sodium intake", "Exercise regularly — at least 150 min/week", "Maintain a healthy body weight", "Limit alcohol consumption"],
        "recommendations": "Lifestyle modification plus antihypertensive medication as prescribed. Regular BP monitoring at home is recommended.",
        "severity": "Moderate"
    },
    "Pneumonia": {
        "description": "An infection that inflames air sacs in one or both lungs, which may fill with fluid.",
        "precautions": ["Get pneumococcal and flu vaccines", "Quit smoking if applicable", "Practise thorough hand hygiene", "Avoid close contact with sick individuals"],
        "recommendations": "Antibiotics for bacterial pneumonia. Hospitalisation may be required for severe cases or vulnerable patients.",
        "severity": "High"
    },
    "Migraine": {
        "description": "A neurological condition characterised by recurring severe headaches, often with nausea and light sensitivity.",
        "precautions": ["Identify and avoid personal triggers", "Keep a consistent sleep schedule", "Stay well hydrated throughout the day", "Manage stress with relaxation techniques"],
        "recommendations": "Pain relief medication, rest in a quiet dark room, and preventive daily medication if attacks are frequent.",
        "severity": "Moderate"
    },
    "Gastritis": {
        "description": "Inflammation of the stomach lining, causing pain, nausea, and digestive discomfort.",
        "precautions": ["Avoid spicy, fatty, and acidic foods", "Eat smaller, more frequent meals", "Limit alcohol and caffeine", "Manage stress actively"],
        "recommendations": "Antacids or proton pump inhibitors. If H. pylori is suspected, antibiotic treatment is needed. See a gastroenterologist.",
        "severity": "Mild"
    },
    "Asthma": {
        "description": "A chronic respiratory condition causing airway inflammation and recurring breathing difficulties.",
        "precautions": ["Identify and avoid your triggers", "Keep a rescue inhaler accessible at all times", "Monitor air quality levels", "Attend regular asthma reviews"],
        "recommendations": "Use prescribed controller and reliever inhalers as directed. Have a written asthma action plan.",
        "severity": "Moderate"
    },
    "Chickenpox": {
        "description": "A highly contagious viral infection caused by varicella-zoster virus, producing an itchy blister rash.",
        "precautions": ["Get the varicella vaccine", "Avoid contact with infected persons", "Do not scratch blisters", "Maintain good skin hygiene"],
        "recommendations": "Calamine lotion for itch relief. Antiviral drugs for severe cases. Rest and fluids. Keep nails trimmed to prevent scarring.",
        "severity": "Mild"
    },
    "Arthritis": {
        "description": "Joint inflammation causing pain, stiffness, swelling, and reduced range of motion.",
        "precautions": ["Maintain a healthy body weight", "Stay physically active with low-impact exercise", "Protect joints during activities", "Eat anti-inflammatory foods"],
        "recommendations": "Physical therapy, NSAIDs for pain, and disease-modifying drugs for inflammatory types. Consult a rheumatologist.",
        "severity": "Moderate"
    },
    "Urinary Tract Infection": {
        "description": "A bacterial infection affecting the urinary system — bladder, kidneys, or urethra.",
        "precautions": ["Drink 8+ glasses of water daily", "Practise good genital hygiene", "Urinate after sexual intercourse", "Avoid holding urine for long periods"],
        "recommendations": "Antibiotics as prescribed. Increase fluid intake. Cranberry products may help prevent recurrence.",
        "severity": "Mild"
    },
    "Anemia": {
        "description": "A condition where you lack sufficient healthy red blood cells to carry adequate oxygen to your tissues.",
        "precautions": ["Eat iron-rich foods: red meat, lentils, spinach", "Pair iron foods with vitamin C to boost absorption", "Have regular blood count checks", "Avoid tea/coffee immediately after iron-rich meals"],
        "recommendations": "Iron or B12 supplements depending on type. Treat the underlying cause. Dietary changes are essential.",
        "severity": "Moderate"
    },
}

SYMPTOM_DISEASE_MAP = {
    "Influenza (Flu)":         ["fever","cough","fatigue","body_aches","headache","chills","sore_throat","runny_nose"],
    "Common Cold":             ["runny_nose","sneezing","sore_throat","cough","mild_fever","congestion","watery_eyes"],
    "Dengue Fever":            ["high_fever","severe_headache","joint_pain","muscle_pain","rash","nausea","vomiting","fatigue"],
    "Malaria":                 ["high_fever","chills","sweating","headache","nausea","vomiting","muscle_pain","fatigue"],
    "Typhoid Fever":           ["sustained_fever","weakness","abdominal_pain","headache","diarrhea","loss_of_appetite","rash"],
    "Diabetes":                ["increased_thirst","frequent_urination","fatigue","blurred_vision","slow_healing","weight_loss","hunger"],
    "Hypertension":            ["headache","dizziness","blurred_vision","chest_pain","shortness_of_breath","nosebleed","fatigue"],
    "Pneumonia":               ["cough","fever","chills","shortness_of_breath","chest_pain","fatigue","nausea"],
    "Migraine":                ["severe_headache","nausea","vomiting","light_sensitivity","sound_sensitivity","visual_disturbances","dizziness"],
    "Gastritis":               ["abdominal_pain","nausea","vomiting","loss_of_appetite","bloating","indigestion","burning_sensation"],
    "Asthma":                  ["shortness_of_breath","wheezing","cough","chest_tightness","difficulty_breathing","fatigue"],
    "Chickenpox":              ["rash","itching","fever","fatigue","headache","loss_of_appetite","blisters"],
    "Arthritis":               ["joint_pain","joint_stiffness","swelling","reduced_range_of_motion","fatigue","warmth_around_joints"],
    "Urinary Tract Infection": ["burning_urination","frequent_urination","cloudy_urine","pelvic_pain","strong_odor_urine","fever"],
    "Anemia":                  ["fatigue","weakness","pale_skin","shortness_of_breath","dizziness","headache","cold_hands"],
}

ALL_SYMPTOMS = sorted({s for syms in SYMPTOM_DISEASE_MAP.values() for s in syms})
SYMPTOM_LABELS = {s: s.replace("_", " ").title() for s in ALL_SYMPTOMS}


def _make_data(n=200, noise=0.05):
    rows = []
    for disease, syms in SYMPTOM_DISEASE_MAP.items():
        for _ in range(n):
            row = {s: 0 for s in ALL_SYMPTOMS}
            for s in syms:
                row[s] = 1
            for s in ALL_SYMPTOMS:
                if np.random.random() < noise:
                    row[s] = 1 - row[s]
            row['disease'] = disease
            rows.append(row)
    return pd.DataFrame(rows)


class DiseasePredictor:
    def __init__(self):
        self.symptoms = ALL_SYMPTOMS
        self.symptom_labels = SYMPTOM_LABELS
        self.disease_info = DISEASE_INFO
        self.le = LabelEncoder()
        self._train()

    def _train(self):
        df = _make_data()
        X = df[self.symptoms].values
        y = self.le.fit_transform(df['disease'].values)
        Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42)
        self.model = RandomForestClassifier(n_estimators=200, max_depth=15, random_state=42, class_weight='balanced')
        self.model.fit(Xtr, ytr)
        self.accuracy = self.model.score(Xte, yte)

    def predict(self, selected):
        if not selected:
            return None
        fv = np.array([[1 if s in selected else 0 for s in self.symptoms]])
        proba = self.model.predict_proba(fv)[0]
        idx = np.argmax(proba)
        disease = self.le.inverse_transform([idx])[0]
        top3_idx = np.argsort(proba)[::-1][:3]
        top3 = [{"disease": self.le.inverse_transform([i])[0], "confidence": float(proba[i])} for i in top3_idx]
        info = self.disease_info.get(disease, {})
        return {
            "disease": disease,
            "confidence": float(proba[idx]),
            "top3": top3,
            "description": info.get("description", ""),
            "precautions": info.get("precautions", []),
            "recommendations": info.get("recommendations", ""),
            "severity": info.get("severity", "Unknown"),
            "model_accuracy": self.accuracy,
        }

    def get_symptom_categories(self):
        return {
            "🌡️ Fever & Temperature":  ["fever","high_fever","mild_fever","sustained_fever","chills","sweating"],
            "🤧 Respiratory":          ["cough","runny_nose","sneezing","sore_throat","congestion","shortness_of_breath","wheezing","difficulty_breathing"],
            "🤕 Pain":                 ["headache","severe_headache","body_aches","joint_pain","muscle_pain","chest_pain","abdominal_pain","pelvic_pain","burning_sensation"],
            "😴 General & Systemic":   ["fatigue","weakness","loss_of_appetite","weight_loss","hunger","slow_healing","pale_skin","cold_hands"],
            "🤢 Digestive":            ["nausea","vomiting","diarrhea","bloating","indigestion"],
            "👁️ Sensory & Other":      ["rash","itching","blisters","blurred_vision","dizziness","light_sensitivity","sound_sensitivity","visual_disturbances","watery_eyes","swelling","increased_thirst","frequent_urination","burning_urination","cloudy_urine","strong_odor_urine","nosebleed","warmth_around_joints","reduced_range_of_motion","joint_stiffness","chest_tightness"],
        }
