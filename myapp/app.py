from flask import Flask, render_template, request, jsonify
import http.client
import json

app = Flask(__name__)

# Saavn API configuration
SAAVN_API_HOST = "saavn.dev"


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/search', methods=['GET'])
def search():
    query = request.args.get('query')
    if query:
        conn = http.client.HTTPSConnection(SAAVN_API_HOST)
        conn.request("GET", f"/api/search?query={query}")
        res = conn.getresponse()
        data = res.read()
        data = json.loads(data.decode("utf-8"))
        print(data)
        return jsonify(data)
    return jsonify({"error": "No query provided"}), 400


@app.route('/song/<song_id>', methods=['GET'])
def get_song(song_id):
    conn = http.client.HTTPSConnection(SAAVN_API_HOST)
    conn.request("GET", f"/api/songs/{song_id}")
    res = conn.getresponse()
    data = res.read()

    song_data = json.loads(data.decode("utf-8"))
    song_details = song_data['data'][0]
    download_urls = song_details['downloadUrl']
    desired_quality = '320kbps'
    download_url = None

    for url_info in download_urls:
        if url_info['quality'] == desired_quality:
            download_url = url_info['url']
            break

    song_details['media_url'] = download_url
    return render_template('song.html', song=song_details)


if __name__ == '__main__':
    app.run(debug=True)
