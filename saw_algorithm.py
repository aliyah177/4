"""
Implementasi Algoritma SAW (Simple Additive Weighting)
untuk Sistem Rekomendasi Smartphone
"""

class SAW:
    def __init__(self, alternatives, criteria, weights, criteria_types):
        """
        Initialize SAW algorithm
        
        Parameters:
        - alternatives: list of alternative names (smartphone names)
        - criteria: dict of criteria values for each alternative
        - weights: dict of weights for each criterion
        - criteria_types: dict indicating 'benefit' or 'cost' for each criterion
        """
        self.alternatives = alternatives
        self.criteria = criteria
        self.weights = weights
        self.criteria_types = criteria_types
        self.normalized_matrix = {}
        self.preference_values = {}
        
    def normalize(self):
        """
        Normalisasi matriks keputusan
        - Benefit: rij = xij / max(xij)
        - Cost: rij = min(xij) / xij
        """
        self.normalized_matrix = {alt: {} for alt in self.alternatives}
        
        # Get all criteria names
        criteria_names = list(self.criteria[self.alternatives[0]].keys())
        
        for criterion in criteria_names:
            # Get all values for this criterion
            values = [self.criteria[alt][criterion] for alt in self.alternatives]
            
            if self.criteria_types[criterion] == 'benefit':
                # Benefit: higher is better
                max_value = max(values)
                for alt in self.alternatives:
                    self.normalized_matrix[alt][criterion] = self.criteria[alt][criterion] / max_value
            else:
                # Cost: lower is better
                min_value = min(values)
                for alt in self.alternatives:
                    self.normalized_matrix[alt][criterion] = min_value / self.criteria[alt][criterion]
    
    def calculate_preference(self):
        """
        Hitung nilai preferensi untuk setiap alternatif
        Vi = Σ(wj * rij)
        """
        self.preference_values = {}
        
        for alt in self.alternatives:
            total = 0
            for criterion, weight in self.weights.items():
                total += weight * self.normalized_matrix[alt][criterion]
            self.preference_values[alt] = total
    
    def get_ranking(self):
        """
        Dapatkan ranking alternatif berdasarkan nilai preferensi
        Returns: list of tuples (alternative, score) sorted by score descending
        """
        ranking = sorted(self.preference_values.items(), key=lambda x: x[1], reverse=True)
        return ranking
    
    def run(self):
        """
        Jalankan algoritma SAW lengkap
        Returns: ranking results
        """
        self.normalize()
        self.calculate_preference()
        return self.get_ranking()
    
    def get_detailed_results(self):
        """
        Dapatkan hasil detail termasuk matriks ternormalisasi
        """
        return {
            'normalized_matrix': self.normalized_matrix,
            'preference_values': self.preference_values,
            'ranking': self.get_ranking()
        }
