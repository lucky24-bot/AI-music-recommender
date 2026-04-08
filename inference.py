from recommend import Recommender

_recommender = None

def get_recommender():
    global _recommender
    if _recommender is None:
        _recommender = Recommender()
    return _recommender

def reset():
    global _recommender
    _recommender = None

def predict(input_data: dict) -> dict:
    mood = input_data.get("mood", "Happy")
    genre = input_data.get("genre", "Pop")
    language = input_data.get("language", "English")
    n = input_data.get("n", 3)

    rec = get_recommender()
    songs = rec.recommend_songs(mood, genre, language, n)
    return {"recommendations": songs}
