from flask import Flask, request, jsonify, render_template
import joblib

app = Flask(__name__)

movies = joblib.load(open('C:\\Users\\princ\\Downloads\\Programs\\pythonProject1\\movies_list.joblib', 'rb'))
similarity = joblib.load(open('C:\\Users\\princ\\Downloads\\Programs\\pythonProject1\\similarity.joblib', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def recommend():
    data = request.get_json()
    movie = data.get('movie')
    if not movie:
        return jsonify({"error": "No movie provided"}), 400
    
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    recommendations = movies.iloc[[i[0] for i in movies_list]]['title'].values
    return jsonify({"recommendations": list(recommendations)})

if __name__ == '__main__':
    app.run(debug=True)
