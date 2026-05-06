from flask import Blueprint, jsonify, request
from ..services.github_services import(
   get_contributors,
   get_repo_details,
   get_commits,
   get_languages,
   get_repo_activity
)

print("repo_routes loaded")

repo_bp = Blueprint("repo", __name__)

@repo_bp.route("/repo/<owner>/<repo>", methods=["GET"])
def repo_info(owner, repo):
    data = get_repo_details(owner, repo)
    if data:
        return jsonify({
            "name": data["full_name"],
            "stars": data["stargazers_count"],
            "forks": data["forks_count"],
            "issues": data["open_issues_count"],
            "updated": data["updated_at"]
        })
    return jsonify({"error": "Repo not found"}), 404


@repo_bp.route("/repo/<owner>/<repo>/contributors", methods=["GET"])
def repo_contributors(owner, repo):
    data = get_contributors(owner, repo)

    if not data:
        return jsonify({"error": "Repo not found"}), 404

    return jsonify([
        {
            "username": c["login"],
            "contributions": c["contributions"]
        } for c in data[:10]   # limit to top 10
    ])


@repo_bp.route("/repo/<owner>/<repo>/languages", methods=["GET"])
def repo_languages(owner, repo):
    data = get_languages(owner, repo)

    if not data:
        return jsonify({"error": "Repo not found"}), 404

    return jsonify(data)

@repo_bp.route("/repo/<owner>/<repo>/commits", methods=["GET"])
def repo_commits(owner, repo):
    data = get_commits(owner, repo)

    if not data:
        return jsonify({"error": "Repo not found"}), 404

    return jsonify([
        {
            "message": c["commit"]["message"],
            "author": c["commit"]["author"]["name"]
        } for c in data[:10]
    ])

@repo_bp.route("/repo/<owner>/<repo>/activity", methods=["GET"])
def repo_activity(owner, repo):
    data = get_repo_activity(owner, repo)

    if not data:
        return jsonify({"error": "Repo not found"}), 404

    return jsonify([
        {
            "type": event["type"],
            "actor": event["actor"]["login"]
        } for event in data[:10]
    ])


@repo_bp.route("/test")
def test():
    return "working"