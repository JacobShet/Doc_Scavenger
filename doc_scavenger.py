import requests

response = requests.get(
    "https://api.github.com/search/repositories",
    params={
        "q": "org:google",
        "sort": "stars",
        "order": "desc",
        "per_page": 3
    },
    headers={"Accept": "application/vnd.github+json"}
)

repos = response.json()['items']
for repo in repos:
    print(f"    {repo['name']}")
    print(f"        Description: {repo.get('description')}")
    print(f"        Stars: {repo.get('stargazers_count')}")
    print(f"        Language: {repo.get('language') or 'Not-Specified'}")
    print()

print(f"Remaining Rate Limit: {response.headers.get('X-RateLimit-Remaining', 'N/A')}")