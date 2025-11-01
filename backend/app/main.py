
# backend/app.py
from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime

# Import your analysis modules
from app.url_analysis import check_url
from app.content_analysis import analyze_content

app = Flask(__name__)
CORS(app)

@app.route('/api/analyze', methods=['POST'])
def analyze():
    try:
        data = request.get_json()
        url = data.get('url')

        if not url:
            return jsonify({"error": "URL is required"}), 400

        # Perform both analyses
        url_result = check_url(url)
        content_result = analyze_content(url)

        response = {
            "url_checked": url,
            "url_analysis": url_result,
            "content_analysis": content_result,
            "timestamp": datetime.now().isoformat()
        }

        return jsonify(response)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    # Use port 8000 to match your frontend fetch call
    app.run(host='127.0.0.1', port=5000, debug=True)
