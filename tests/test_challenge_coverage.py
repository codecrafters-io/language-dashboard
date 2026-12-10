from src.utils import Challenge

# Every build-your-own-* repo in codecrafters-io with a course-definition.yml,
# as of 2026-12-10: (repo slug, release_status, has a dockerfiles/ folder).
# Kept as a static fixture rather than a GitHub API call so the suite runs
# offline and fails loudly when a new course is added without a Challenge
# member instead of silently dropping out of the dashboard.
COURSE_REPOS = [
    ("build-your-own-bittorrent", "live", True),
    ("build-your-own-claude-code", "beta", True),
    ("build-your-own-cloudflare", "alpha", True),
    ("build-your-own-course-slug-1", "alpha", True),
    ("build-your-own-dns-server", "live", True),
    ("build-your-own-docker", "deprecated", True),
    ("build-your-own-dummy", "alpha", True),
    ("build-your-own-firewall", "early_access", True),
    ("build-your-own-git", "live", True),
    ("build-your-own-gleam-chess-bot", "deprecated", True),
    ("build-your-own-gleam-chess-bot-js", "deprecated", True),
    ("build-your-own-grep", "live", True),
    ("build-your-own-http-server", "live", True),
    ("build-your-own-inference-engine", "early_access", True),
    ("build-your-own-interpreter", "live", True),
    ("build-your-own-kafka", "live", True),
    ("build-your-own-redis", "live", True),
    ("build-your-own-shell", "live", True),
    ("build-your-own-sqlite", "live", True),
    ("build-your-own-tokenizer", "early_access", True),
    ("build-your-own-writers-stg", "alpha", True),
]

PUBLISHED_RELEASE_STATUSES = {"early_access", "beta", "live"}


def test_every_published_course_with_dockerfiles_is_a_challenge() -> None:
    challenges = {challenge.value for challenge in Challenge}

    missing = sorted(
        repo
        for repo, release_status, has_dockerfiles in COURSE_REPOS
        if release_status in PUBLISHED_RELEASE_STATUSES
        and has_dockerfiles
        and repo not in challenges
    )

    assert missing == [], (
        f"Published courses with a dockerfiles/ folder are missing from the "
        f"Challenge enum: {missing}"
    )
