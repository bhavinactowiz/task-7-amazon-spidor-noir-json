import json
import re

INPUT_FILE  = "amazon_spider_noir.json"   # <-- change to your input file name
OUTPUT_FILE = "spider_noir_output.json"   # <-- change to your desired output file name
BASE_URL    = "https://www.primevideo.com"

# ─── Helpers ────────────────────────────────────────────────────────────────

def safe_get(obj, *keys):
    for key in keys:
        if obj is None:
            return None
        try:
            obj = obj[key]
        except (KeyError, IndexError, TypeError):
            return None
    return obj

def clean_url(raw: str):
    if not raw:
        return None
    cleaned = re.sub(r"^/region/[^/]+", "", raw)
    cleaned = cleaned.split("?")[0].rstrip("/")
    return f"{BASE_URL}{cleaned}"

def compact_from_link(link: str):
    if not link:
        return None
    m = re.search(r"/detail/([A-Z0-9]+)", link)
    return m.group(1) if m else None

# ─── Series-level extractors ────────────────────────────────────────────────

def extract_series_id(atf_state, series_gti):
    return safe_get(atf_state, "self", series_gti, "compactGTI")

def extract_series_url(prep):
    return safe_get(prep, "head", "seoMetadata", "canonicalUrl")

def extract_title(atf_state, series_gti):
    return safe_get(atf_state, "detail", "headerDetail", series_gti, "parentTitle")

def extract_is_new_series(btf_state, series_gti):
    try:
        entities = btf_state["containers"][series_gti][1].get("entities", [])
        for entity in entities:
            msg = safe_get(entity, "entitlementCues", "titleMetadataBadge", "message")
            if isinstance(msg, str) and "new" in msg.lower():
                return True
    except (KeyError, IndexError, TypeError):
        pass
    return False

def extract_ranking(atf_state, series_gti):
    return safe_get(
        atf_state, "action", "atf", series_gti,
        "messages", "highValueMessage", "dvMessage", "string"
    )

def extract_synopsis(atf_state, series_gti):
    return safe_get(atf_state, "detail", "headerDetail", series_gti, "synopsis")

def extract_genres(atf_state, series_gti):
    genres = safe_get(atf_state, "detail", "headerDetail", series_gti, "genres") or []
    return [g["text"] for g in genres if isinstance(g, dict) and g.get("text")]

def extract_imdb_rating(atf_state, series_gti):
    score = safe_get(atf_state, "imdb", series_gti, "score")
    try:
        return float(score)
    except (TypeError, ValueError):
        return None

def extract_release_year(btf_state, ep_gti):
    year = safe_get(btf_state, "detail", "detail", ep_gti, "releaseYear")
    try:
        return int(year)
    except (TypeError, ValueError):
        return None

def extract_total_seasons(prep):
    raw = safe_get(prep, "body", "atf", "strings", "DV_WEB_ONE_SEASON")
    if raw:
        m = re.search(r"\d+", str(raw))
        if m:
            return int(m.group())
    return None

def extract_content_advisory(btf_state, series_gti):
    descriptors = safe_get(btf_state, "metadata", series_gti, "contentDescriptors")
    if isinstance(descriptors, list):
        return [d for d in descriptors if isinstance(d, str)]
    return []

def extract_audio_languages(atf_state, series_gti):
    tracks = safe_get(atf_state, "detail", "headerDetail", series_gti, "audioTracks") or []
    return [t for t in tracks if isinstance(t, str)]

def extract_subtitles(atf_state, series_gti):
    subs = safe_get(atf_state, "detail", "headerDetail", series_gti, "subtitles") or []
    return [s for s in subs if isinstance(s, str)]

def extract_creators_and_cast(atf_state, series_gti):
    contrib = safe_get(atf_state, "detail", "headerDetail", series_gti, "contributors") or {}

    def names(lst):
        return [p["name"] for p in (lst or []) if isinstance(p, dict) and p.get("name")]

    studios_raw = safe_get(atf_state, "detail", "headerDetail", series_gti, "studios") or []
    studio_str = ", ".join(
        s["name"] if isinstance(s, dict) else str(s) for s in studios_raw if s
    ) or None

    return {
        "directors": names(contrib.get("directors")),
        "producers":  names(contrib.get("producers")),
        "cast":       names(contrib.get("cast")),
        "studio":     studio_str,
    }

# ─── Trailers & Bonus ───────────────────────────────────────────────────────

def extract_trailers_and_bonus(btf_state, series_gti):
    entities = safe_get(btf_state, "containers", series_gti, 0, "entities") or []
    results = []
    for e in entities:
        if not isinstance(e, dict):
            continue
        raw_link = safe_get(e, "link", "url")
        compact  = compact_from_link(raw_link)
        video_url = f"{BASE_URL}/detail/{compact}" if compact else clean_url(raw_link)

        results.append({
            "title":            e.get("displayTitle"),
            "video_stream_url": video_url,
            "thumbnail_url":    safe_get(e, "images", "boxart", "url"),
            "content_rating":   safe_get(e, "maturityRatingBadge", "displayText"),
            "duration":         e.get("runtime"),
        })
    return results

# ─── Episodes ───────────────────────────────────────────────────────────────

def extract_episode(btf_state, atf_state, ep_gti, series_gti):
    detail = safe_get(btf_state, "detail", "detail", ep_gti) or {}

    ep_num = detail.get("episodeNumber")
    try:
        ep_num = int(ep_num)
    except (TypeError, ValueError):
        pass

    compact = safe_get(btf_state, "self", ep_gti, "compactGTI")
    if not compact:
        raw_link = safe_get(btf_state, "self", ep_gti, "link")
        compact  = compact_from_link(raw_link)
    episode_url = f"{BASE_URL}/detail/{compact}" if compact else None

    thumbnail = safe_get(detail, "images", "covershot")
    if isinstance(thumbnail, dict):
        thumbnail = thumbnail.get("url") or thumbnail.get("src")

    duration = detail.get("duration")
    try:
        duration = int(duration)
    except (TypeError, ValueError):
        pass

    content_rating = safe_get(
        atf_state, "metadata", series_gti, "maturityRating", "displayText"
    )

    return {
        "episode_number": ep_num,
        "episode_title":  detail.get("title"),
        "episode_url":    episode_url,
        "thumbnail_url":  thumbnail,
        "synopsis":       detail.get("synopsis"),
        "content_rating": content_rating,
        "duration":       duration,
        "release_date":   detail.get("releaseDate"),
    }

# ─── Seasons ────────────────────────────────────────────────────────────────

def extract_seasons(btf_state, atf_state, series_gti):
    seasons_meta = safe_get(atf_state, "seasons", series_gti) or []

    ep_detail_map = safe_get(btf_state, "detail", "detail") or {}
    ep_gtis = [k for k in ep_detail_map if k != series_gti]

    total_episodes = safe_get(btf_state, "episodeList", "totalCardSize")
    try:
        total_episodes = int(total_episodes)
    except (TypeError, ValueError):
        total_episodes = len(ep_gtis)

    episodes = [extract_episode(btf_state, atf_state, gti, series_gti) for gti in ep_gtis]
    episodes.sort(key=lambda e: e["episode_number"] if isinstance(e["episode_number"], int) else 999)

    result = []
    for season in seasons_meta:
        result.append({
            "season_label":         season.get("displayName"),
            "total_episodes_count": total_episodes,
            "episodes":             episodes,
        })

    if not result:
        result = [{"season_label": "Season 1", "total_episodes_count": total_episodes, "episodes": episodes}]

    return result

# ─── Master builder ──────────────────────────────────────────────────────────

def build_series_json(page_data: dict) -> dict:
    prep      = page_data["init"]["preparations"]
    atf_state = prep["body"]["atf"]["state"]
    btf_state = prep["body"]["btf"]["state"]

    self_map = atf_state.get("self", {})
    series_gti = next(
        (k for k, v in self_map.items() if isinstance(v, dict) and v.get("titleType") == "season"),
        next(iter(self_map), None)
    )
    if not series_gti:
        raise ValueError("Could not determine series GTI.")

    ep_detail_map = safe_get(btf_state, "detail", "detail") or {}
    first_ep_gti  = next((k for k in ep_detail_map if k != series_gti), series_gti)

    return {
        "series_id":           extract_series_id(atf_state, series_gti),
        "series_url":          extract_series_url(prep),
        "title":               extract_title(atf_state, series_gti),
        "is_new_series":       extract_is_new_series(btf_state, series_gti),
        "ranking":             extract_ranking(atf_state, series_gti),
        "synopsis":            extract_synopsis(atf_state, series_gti),
        "genres":              extract_genres(atf_state, series_gti),
        "imdb_rating":         extract_imdb_rating(atf_state, series_gti),
        "release_year":        extract_release_year(btf_state, first_ep_gti),
        "total_seasons_count": extract_total_seasons(prep),
        "content_advisory":    extract_content_advisory(btf_state, series_gti),
        "audio_languages":     extract_audio_languages(atf_state, series_gti),
        "subtitles":           extract_subtitles(atf_state, series_gti),
        "creators_and_cast":   extract_creators_and_cast(atf_state, series_gti),
        "trailers_and_bonus":  extract_trailers_and_bonus(btf_state, series_gti),
        "seasons":             extract_seasons(btf_state, atf_state, series_gti),
    }

# ─── Entry point ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print(f"Reading  → {INPUT_FILE}")
    with open(INPUT_FILE, encoding="utf-8") as f:
        page_data = json.load(f)

    result = build_series_json(page_data)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=4, ensure_ascii=False)

    print(f"Created  → {OUTPUT_FILE}")
    print(f"Title    : {result['title']}")
    print(f"Episodes : {result['seasons'][0]['total_episodes_count']}")
    print(f"Trailers : {len(result['trailers_and_bonus'])}")