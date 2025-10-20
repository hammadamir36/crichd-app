# app.py
from flask import Flask, render_template, request, render_template_string
import feedparser

app = Flask(__name__)

# --- Your TV‑stream links  ---
STREAMS = {
    "Sky Sports Cricket": ["https://soplay.pro/embed2.php?id=skysp2", "https://thedaddy.to/embed/stream-65.php"],
    "Willow": ["https://soplay.pro/embed2.php?id=willow", "https://thedaddy.to/embed/stream-346.php"],
    "Willow Extra": ["https://thedaddy.to/embed/stream-598.php"],
    "T Sports": ["https://soplay.pro/embed2.php?id=gtv"],
    "Sony Sports Ten 1": ["https://soplay.pro/embed2.php?id=ten1"],
    "Sony Sports Ten 2": ["https://soplay.pro/embed2.php?id=ten2"],
    "Sony Sports Ten 3": ["https://soplay.pro/embed2.php?id=ten3"],
    "Star Sports 1": ["https://soplay.pro/embed2.php?id=starsp", "https://thedaddy.to/embed/stream-267.php"],
    "Star Sports 2": ["https://soplay.pro/embed2.php?id=starsp2"],
    "Star Sports Hindi": ["https://soplay.pro/embed2.php?id=starsp3", "https://thedaddy.to/embed/stream-268.php"],
    "A Sports": ["https://soplay.pro/embed2.php?id=asports"],
    "Ten Sports": ["https://thedaddy.to/embed/stream-741.php", "https://soplay.pro/embed2.php?id=tensp"]
}

# ESPNcricinfo live‑scores RSS URL
ESPN_FEED = "https://www.espncricinfo.com/rss/livescores.xml"

@app.route('/')
def index():
    feed = feedparser.parse(ESPN_FEED)
    scores = [
        {"title": entry.title, "link": entry.link}
        for entry in feed.entries
    ]
    return render_template('index.html', streams=STREAMS, scores=scores)

@app.route('/scores')
def scores_only():
    feed = feedparser.parse(ESPN_FEED)
    scores = [
        {"title": entry.title, "link": entry.link}
        for entry in feed.entries
    ]
    snippet = render_template_string("""
    <div class="cric-bar__scroll">
      {% for score in scores %}
        <a href="{{ score.link }}" target="_blank" class="cric-bar__item">
          <div class="cric-bar__status">LIVE</div>
          <div class="cric-bar__title">{{ score.title }}</div>
        </a>
      {% else %}
        <div class="text-light">No live matches right now.</div>
      {% endfor %}
    </div>
    """, scores=scores)
    return snippet

@app.route('/watch')
def watch():
    name = request.args.get('name')
    index = int(request.args.get('link', 0))
    stream_url = STREAMS.get(name, [None])[index]
    return render_template('view.html', url=stream_url, name=name)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
