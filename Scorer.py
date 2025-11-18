from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import pickle
import os

class MLScorer:
    """Machine Learning Model untuk scoring"""
    
    def __init__(self):
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.label_encoder = LabelEncoder()
        self.is_trained = False
        self.model_path = 'interview_model.pkl'
        
        if os.path.exists(self.model_path):
            self.load_model()
    
    def train_model(self, X, y):
        """Train model dengan data interview"""
        y_encoded = self.label_encoder.fit_transform(y)
        self.model.fit(X, y_encoded)
        self.is_trained = True
    
    def predict_score_category(self, features):
        """Prediksi kategori score"""
        if not self.is_trained:
            return 'baik'
        
        prediction = self.model.predict([features])[0]
        return self.label_encoder.inverse_transform([prediction])[0]
    
    def save_model(self):
        """Simpan model"""
        with open(self.model_path, 'wb') as f:
            pickle.dump({'model': self.model, 'encoder': self.label_encoder, 
                        'trained': self.is_trained}, f)
    
    def load_model(self):
        """Load model"""
        try:
            with open(self.model_path, 'rb') as f:
                data = pickle.load(f)
                self.model = data['model']
                self.label_encoder = data['encoder']
                self.is_trained = data['trained']
        except:
            pass