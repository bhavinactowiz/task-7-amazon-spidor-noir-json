import json
from urllib.parse import urlparse

BASE_URL = "https://www.primevideo.com"


# ----------------------------------------------------------
# Read JSON
# ----------------------------------------------------------
def read_json(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


# ----------------------------------------------------------
# Write JSON
# ----------------------------------------------------------
def write_json(file_path, data):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


# ----------------------------------------------------------
# Safe Nested Get
# ----------------------------------------------------------
def safe_get(data, *keys, default=None):
    current = data

    for key in keys:

        if isinstance(current, dict):
            current = current.get(key, default)

        elif isinstance(current, list):

            if isinstance(key, int):

                if 0 <= key < len(current):
                    current = current[key]
                else:
                    return default

            else:
                return default

        else:
            return default

    return current


# ----------------------------------------------------------
# Return first dictionary value
# ----------------------------------------------------------
def first_value(dictionary):

    if isinstance(dictionary, dict) and dictionary:
        return next(iter(dictionary.values()))

    return {}


# ----------------------------------------------------------
# Return first dictionary key
# ----------------------------------------------------------
def first_key(dictionary):

    if isinstance(dictionary, dict) and dictionary:
        return next(iter(dictionary.keys()))

    return ""


# ----------------------------------------------------------
# Clean Prime URL
# ----------------------------------------------------------
def clean_prime_url(url):

    if not url:
        return ""

    url = url.split("?")[0]

    url = url.replace("/region/eu", "")
    url = url.replace("/region/us", "")
    url = url.replace("/region/in", "")

    if not url.startswith("/"):
        url = "/" + url

    return BASE_URL + url


# ----------------------------------------------------------
# Convert List of Dict -> List of values
# Example:
# [{"text":"Drama"},{"text":"Action"}]
#
# becomes
#
# ["Drama","Action"]
# ----------------------------------------------------------
def get_list_values(items, key):

    values = []

    if not isinstance(items, list):
        return values

    for item in items:

        if isinstance(item, dict):

            value = item.get(key)

            if value:
                values.append(value)

    return values


# ----------------------------------------------------------
# Get list of names
# Example:
#
# [{"name":"John"},{"name":"Mike"}]
#
# becomes
#
# ["John","Mike"]
# ----------------------------------------------------------
def get_people_names(items):

    names = []

    if not isinstance(items, list):
        return names

    for person in items:

        if isinstance(person, dict):

            name = person.get("name")

            if name:
                names.append(name)

    return names


# ----------------------------------------------------------
# Get first GTI
#
# Example:
#
# amzn1.dv.gti.xxxxx
# ----------------------------------------------------------
def get_series_gti(data):

    self_data = safe_get(
        data,
        "init",
        "preparations",
        "body",
        "atf",
        "state",
        "self",
        default={}
    )

    for gti, info in self_data.items():

        if info.get("titleType") == "season":
            return gti

    return ""


# ----------------------------------------------------------
# Header Detail
# ----------------------------------------------------------
def get_header(data):

    series_gti = get_series_gti(data)

    return safe_get(
        data,
        "init",
        "preparations",
        "body",
        "atf",
        "state",
        "detail",
        "headerDetail",
        series_gti,
        default={}
    )


# ----------------------------------------------------------
# Metadata
# ----------------------------------------------------------
def get_metadata(data):

    series_gti = get_series_gti(data)

    return safe_get(
        data,
        "init",
        "preparations",
        "body",
        "btf",
        "state",
        "metadata",
        series_gti,
        default={}
    )


# ----------------------------------------------------------
# Self Data
# ----------------------------------------------------------
def get_self_data(data):

    return safe_get(
        data,
        "init",
        "preparations",
        "body",
        "atf",
        "state",
        "self",
        default={}
    )


# ----------------------------------------------------------
# Episode Detail Dictionary
#
# contains every episode
# ----------------------------------------------------------
def get_episode_dictionary(data):

    return safe_get(
        data,
        "init",
        "preparations",
        "body",
        "btf",
        "state",
        "detail",
        "detail",
        default={}
    )
    
# ----------------------------------------------------------
# Build Creators & Cast
# ----------------------------------------------------------
def build_creators_and_cast(data):

    header = get_header(data)

    contributors = header.get("contributors", {})

    studio = ", ".join(header.get("studios", []))

    return {
        "directors": get_people_names(
            contributors.get("directors", [])
        ),

        "producers": get_people_names(
            contributors.get("producers", [])
        ),

        "cast": get_people_names(
            contributors.get("cast", [])
        ),

        "studio": studio
    }


# ----------------------------------------------------------
# Content Advisory
# ----------------------------------------------------------
def build_content_advisory(data):

    metadata = get_metadata(data)

    advisory = []

    for item in metadata.get("contentDescriptors", []):

        if isinstance(item, dict):

            advisory.append(
                item.get("displayText")
                or item.get("text")
                or item.get("description")
            )

        else:

            advisory.append(str(item))

    return advisory


# ----------------------------------------------------------
# Audio Languages
# ----------------------------------------------------------
def build_audio_languages(data):

    header = get_header(data)

    return header.get("audioTracks", [])


# ----------------------------------------------------------
# Subtitles
# ----------------------------------------------------------
def build_subtitles(data):

    header = get_header(data)

    return header.get("subtitles", [])


# ----------------------------------------------------------
# Is New Series
# ----------------------------------------------------------
def is_new_series(data):

    series_gti = get_series_gti(data)

    containers = safe_get(
        data,
        "init",
        "preparations",
        "body",
        "btf",
        "state",
        "containers",
        series_gti,
        default=[]
    )

    try:

        badge = containers[1]["entities"][1]["entitlementCues"] \
            ["titleMetadataBadge"]["message"]

        return badge.upper() == "NEW SERIES"

    except Exception:

        return False


# ----------------------------------------------------------
# IMDb Rating
# ----------------------------------------------------------
def get_imdb_rating(data):

    series_gti = get_series_gti(data)

    return safe_get(
        data,
        "init",
        "preparations",
        "body",
        "atf",
        "state",
        "imdb",
        series_gti,
        "score",
        default=""
    )


# ----------------------------------------------------------
# Ranking
# ----------------------------------------------------------
def get_ranking(data):

    series_gti = get_series_gti(data)

    return safe_get(
        data,
        "init",
        "preparations",
        "body",
        "atf",
        "state",
        "action",
        "atf",
        series_gti,
        "messages",
        "highValueMessage",
        "dvMessage",
        "string",
        default=""
    )


# ----------------------------------------------------------
# Total Seasons
# ----------------------------------------------------------
def get_total_seasons(data):

    strings = safe_get(
        data,
        "init",
        "preparations",
        "body",
        "atf",
        "strings",
        default={}
    )

    if isinstance(strings, dict):

        season_text = strings.get("DV_WEB_ONE_SEASON")

        if season_text:
            return season_text

    return ""


# ----------------------------------------------------------
# Release Year
# ----------------------------------------------------------
def get_release_year(data):

    episodes = get_episode_dictionary(data)

    for _, episode in episodes.items():

        if isinstance(episode, dict):

            year = episode.get("releaseYear")

            if year:
                return year

    return ""


# ----------------------------------------------------------
# Genres
# ----------------------------------------------------------
def get_genres(data):

    header = get_header(data)

    return get_list_values(
        header.get("genres", []),
        "text"
    )


# ----------------------------------------------------------
# Trailer & Bonus
# ----------------------------------------------------------
def build_trailers(data):

    trailers = []

    series_gti = get_series_gti(data)

    containers = safe_get(
        data,
        "init",
        "preparations",
        "body",
        "btf",
        "state",
        "containers",
        series_gti,
        default=[]
    )

    if not containers:
        return trailers

    for container in containers:

        entities = container.get("entities", [])

        for entity in entities:

            if not isinstance(entity, dict):
                continue

            trailers.append({

                "title":
                entity.get("displayTitle", ""),

                "video_stream_url":
                clean_prime_url(
                    safe_get(entity, "link", "url", default="")
                ),

                "thumbnail_url":
                safe_get(
                    entity,
                    "images",
                    "boxart",
                    "url",
                    default=""
                ),

                "content_rating":
                safe_get(
                    entity,
                    "maturityRatingBadge",
                    "displayText",
                    default=""
                ),

                "duration":
                entity.get("runtime", "")

            })

    return trailers

# ----------------------------------------------------------
# Build Single Episode
# ----------------------------------------------------------
def build_episode(gti, episode_data, self_data, content_rating):

    self_info = self_data.get(gti, {})

    thumbnail = ""

    images = episode_data.get("images", {})

    if isinstance(images, dict):
        thumbnail = (
            images.get("covershot")
            or images.get("boxart")
            or images.get("hero")
            or ""
        )

    return {

        "episode_number": episode_data.get("episodeNumber", 0),

        "episode_title": episode_data.get("title", ""),

        "episode_url": clean_prime_url(
            self_info.get("link", "")
        ),

        "thumbnail_url": thumbnail,

        "synopsis": episode_data.get("synopsis", ""),

        "content_rating": content_rating,

        "duration": episode_data.get("duration", ""),

        "release_date": episode_data.get("releaseDate", "")
    }


# ----------------------------------------------------------
# Collect ALL Episodes
#
# Amazon stores every episode separately.
#
# Example:
#
# detail
# ├── amzn1.dv.gti.11111111
# ├── amzn1.dv.gti.22222222
# ├── amzn1.dv.gti.33333333
#
# We iterate over every GTI and merge them into one list.
# ----------------------------------------------------------
def get_all_episodes(data):

    episode_dict = get_episode_dictionary(data)

    self_data = get_self_data(data)

    metadata = get_metadata(data)

    content_rating = safe_get(
        metadata,
        "maturityRating",
        "displayText",
        default=""
    )

    episodes = []

    if not isinstance(episode_dict, dict):
        return episodes

    for gti, episode in episode_dict.items():

        if not isinstance(episode, dict):
            continue

        # Skip anything that is not an episode
        if "episodeNumber" not in episode:
            continue

        episodes.append(
            build_episode(
                gti,
                episode,
                self_data,
                content_rating
            )
        )

    # Sort by episode number
    episodes.sort(
        key=lambda x: x.get("episode_number", 0)
    )

    return episodes


# ----------------------------------------------------------
# Season Label
# ----------------------------------------------------------
def get_season_label(data):

    series_gti = get_series_gti(data)

    seasons = safe_get(
        data,
        "init",
        "preparations",
        "body",
        "atf",
        "state",
        "seasons",
        series_gti,
        default=[]
    )

    if seasons:
        return seasons[0].get("displayName", "")

    return ""


# ----------------------------------------------------------
# Total Episodes
# ----------------------------------------------------------
def get_total_episode_count(data):

    value = safe_get(
        data,
        "init",
        "preparations",
        "body",
        "btf",
        "state",
        "episodeList",
        "totalCardSize",
        default=0
    )

    try:
        return int(value)
    except:
        return 0


# ----------------------------------------------------------
# Build Seasons
# ----------------------------------------------------------
def build_seasons(data):

    return [

        {

            "season_label":
            get_season_label(data),

            "total_episodes_count":
            get_total_episode_count(data),

            "episodes":
            get_all_episodes(data)

        }

    ]
# ----------------------------------------------------------
# Build Final Output
# ----------------------------------------------------------
def build_output(data):

    header = get_header(data)

    series_gti = get_series_gti(data)

    self_data = get_self_data(data)

    series_self = self_data.get(series_gti, {})

    output = {

        "series_id":
        series_self.get("compactGTI", ""),

        "series_url":
        clean_prime_url(
            safe_get(
                data,
                "init",
                "preparations",
                "head",
                "seoMetadata",
                "canonicalUrl",
                default=""
            )
        ),

        "title":
        header.get("parentTitle", ""),

        "is_new_series":
        is_new_series(data),

        "ranking":
        get_ranking(data),

        "synopsis":
        header.get("synopsis", ""),

        "genres":
        get_genres(data),

        "imdb_rating":
        get_imdb_rating(data),

        "release_year":
        get_release_year(data),

        "total_seasons_count":
        get_total_seasons(data),

        "content_advisory":
        build_content_advisory(data),

        "audio_languages":
        build_audio_languages(data),

        "subtitles":
        build_subtitles(data),

        "creators_and_cast":
        build_creators_and_cast(data),

        "trailers_and_bonus":
        build_trailers(data),

        "seasons":
        build_seasons(data)

    }

    return output


# ----------------------------------------------------------
# Main
# ----------------------------------------------------------
def main():

    INPUT_FILE = "amazon_spider_noir.json"

    OUTPUT_FILE = "output.json"

    data = read_json(INPUT_FILE)

    result = build_output(data)

    write_json(OUTPUT_FILE, result)

    print("Parsing Completed Successfully.")


if __name__ == "__main__":
    main()