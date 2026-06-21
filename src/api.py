import requests

# ====================== Get Movie by ID ======================

def get_info_by_id(movie_id):
    url = f"https://moviesapi.ir/api/v1/movies/{movie_id}"
    response = requests.get(url)
    if response.status_code != 200:
        return "Error"
    else:
        response = response.json()
        title = response['title']
        country = response['country']
        year = response['year']
        imdb_rating = response['imdb_rating']
        return title, country, year, imdb_rating

# ====================== Get Movie by Name ======================

def get_info_by_movie_name(movie_name):
    url = f"https://moviesapi.ir/api/v1/movies"
    parameters = {
        'q':movie_name
    }
    response = requests.get(url, params=parameters)
    if response.status_code != 200:
        return "Error"
    else:
        response = response.json()
        response = response['data'][0]
        title = response['title']
        country = response['country']
        year = response['year']
        imdb_rating = response['imdb_rating']
        return title, country, year, imdb_rating

