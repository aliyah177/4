"""
Flask Application untuk Sistem Rekomendasi Smartphone
menggunakan metode SAW (Simple Additive Weighting)
"""

from flask import Flask, render_template, request, jsonify
from saw_algorithm import SAW
from smartphone_data import (
    get_all_smartphones, 
    get_criteria_data, 
    get_criteria_types,
    format_price
)

app = Flask(__name__)

@app.route('/')
def index():
    """Homepage dengan form input bobot kriteria"""
    smartphones = get_all_smartphones()
    return render_template('index.html', smartphones=smartphones)

@app.route('/calculate', methods=['POST'])
def calculate():
    """
    Endpoint untuk menghitung rekomendasi berdasarkan bobot yang diinput user
    """
    try:
        # Ambil bobot dari form
        weights = {
            'harga': float(request.form.get('weight_harga', 0.2)),
            'kamera': float(request.form.get('weight_kamera', 0.2)),
            'ram': float(request.form.get('weight_ram', 0.2)),
            'baterai': float(request.form.get('weight_baterai', 0.2)),
            'storage': float(request.form.get('weight_storage', 0.2))
        }
        
        # Validasi total bobot = 1
        total_weight = sum(weights.values())
        if abs(total_weight - 1.0) > 0.01:  # Toleransi untuk floating point
            # Normalisasi bobot jika tidak sama dengan 1
            for key in weights:
                weights[key] = weights[key] / total_weight
        
        # Dapatkan data smartphone
        smartphones = get_all_smartphones()
        alternatives = [phone['name'] for phone in smartphones]
        criteria_data = get_criteria_data()
        criteria_types = get_criteria_types()
        
        # Jalankan algoritma SAW
        saw = SAW(alternatives, criteria_data, weights, criteria_types)
        ranking = saw.run()
        detailed_results = saw.get_detailed_results()
        
        # Gabungkan hasil dengan data smartphone lengkap
        results = []
        for rank, (phone_name, score) in enumerate(ranking, 1):
            # Cari data smartphone lengkap
            phone_data = next((p for p in smartphones if p['name'] == phone_name), None)
            if phone_data:
                results.append({
                    'rank': rank,
                    'score': round(score * 100, 2),  # Convert to percentage
                    'phone': phone_data,
                    'normalized': detailed_results['normalized_matrix'][phone_name]
                })
        
        return render_template('result.html', 
                             results=results, 
                             weights=weights,
                             format_price=format_price)
    
    except Exception as e:
        return f"Error: {str(e)}", 400

@app.route('/api/smartphones')
def api_smartphones():
    """API endpoint untuk mendapatkan semua data smartphone"""
    smartphones = get_all_smartphones()
    return jsonify(smartphones)

@app.route('/api/calculate', methods=['POST'])
def api_calculate():
    """API endpoint untuk perhitungan SAW"""
    try:
        data = request.get_json()
        weights = data.get('weights', {
            'harga': 0.2,
            'kamera': 0.2,
            'ram': 0.2,
            'baterai': 0.2,
            'storage': 0.2
        })
        
        # Normalisasi bobot
        total_weight = sum(weights.values())
        for key in weights:
            weights[key] = weights[key] / total_weight
        
        smartphones = get_all_smartphones()
        alternatives = [phone['name'] for phone in smartphones]
        criteria_data = get_criteria_data()
        criteria_types = get_criteria_types()
        
        saw = SAW(alternatives, criteria_data, weights, criteria_types)
        ranking = saw.run()
        
        results = []
        for rank, (phone_name, score) in enumerate(ranking, 1):
            phone_data = next((p for p in smartphones if p['name'] == phone_name), None)
            if phone_data:
                results.append({
                    'rank': rank,
                    'score': round(score * 100, 2),
                    'phone': phone_data
                })
        
        return jsonify({
            'success': True,
            'results': results,
            'weights': weights
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.template_filter('format_price')
def format_price_filter(price):
    """Template filter untuk format harga"""
    return format_price(price)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
