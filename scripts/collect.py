"""Collect this week's candidate Claude skills/plugins with verified numbers.

Runs in GitHub Actions (full internet) every Monday before the Claude cloud routine.
Writes:
  docs/data/candidates.json                 - candidates with 7-day growth, metadata, install commands
  docs/data/snapshots/<YYYY-MM-DD>/*.json   - raw numbers, used to compute next week's growth

Only reads public data. Never runs code from the repositories it inspects.
Usage: GH_TOKEN=... python scripts/collect.py [repo_root]
"""
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
DATA = os.path.join(ROOT, "docs", "data")
SNAP_DIR = os.path.join(DATA, "snapshots")
TOKEN = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN") or ""
UA = "Mozilla/5.0 (skill-weekly collector; +https://github.com/gkwogns95/skill-weekly)"

NOW = dt.datetime.now(dt.timezone.utc)
TODAY = NOW.date()
WINDOW_DAYS = 14          # only items first released within this many days
FRESH_DAYS = 7            # released within this many days -> "fresh"
DETAIL_LIMIT = 45         # how many top candidates get a full repo inspection

GITHUB_QUERIES = [
    "topic:claude-code-plugin",
    "topic:claude-skills",
    "topic:claude-code-skills",
    "topic:agent-skills",
    "topic:claude-code",
    "topic:claude-skill",
    "claude skill in:name,description",
    "claude plugin in:name,description",
    "claude code in:name,description",
    "SKILL.md in:readme claude",
]
OFFICIAL = "anthropics/claude-plugins-official"


# ---------------------------------------------------------------- http helpers
def http_get(url, accept=None, gh=False, retries=3):
    headers = {"User-Agent": UA}
    if accept:
        headers["Accept"] = accept
    if gh and TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code in (403, 429) and gh and attempt < retries - 1:
                time.sleep(20 * (attempt + 1))
                continue
            if e.code == 404:
                return None
            raise
        except urllib.error.URLError:
            if attempt < retries - 1:
                time.sleep(5)
                continue
            raise
    return None


def gh_json(path, accept="application/vnd.github+json"):
    url = path if path.startswith("http") else f"https://api.github.com/{path}"
    body = http_get(url, accept=accept, gh=True)
    return json.loads(body) if body else None


def raw(repo, ref, path):
    return http_get(f"https://raw.githubusercontent.com/{repo}/{ref}/{path}")


def parse_date(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00")).date()


# ---------------------------------------------------------------- snapshots
def load_snapshot(name):
    """Return (date, data) of the saved snapshot closest to 7 days ago (5..10 days old)."""
    if not os.path.isdir(SNAP_DIR):
        return None, None
    best = None
    for d in sorted(os.listdir(SNAP_DIR)):
        try:
            day = dt.date.fromisoformat(d)
        except ValueError:
            continue
        age = (TODAY - day).days
        path = os.path.join(SNAP_DIR, d, name)
        if 5 <= age <= 10 and os.path.exists(path):
            if best is None or abs(age - 7) < abs((TODAY - best[0]).days - 7):
                best = (day, path)
    if not best:
        return None, None
    with open(best[1], encoding="utf-8") as f:
        return best[0], json.load(f)


def save_snapshot(name, data):
    d = os.path.join(SNAP_DIR, TODAY.isoformat())
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, name), "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")


def prune_snapshots(keep_days=70):
    if not os.path.isdir(SNAP_DIR):
        return
    for d in os.listdir(SNAP_DIR):
        try:
            if (TODAY - dt.date.fromisoformat(d)).days > keep_days:
                p = os.path.join(SNAP_DIR, d)
                for fn in os.listdir(p):
                    os.remove(os.path.join(p, fn))
                os.rmdir(p)
        except ValueError:
            pass


# ---------------------------------------------------------------- skills.sh
SKILL_OBJ = re.compile(r'\{"source":"[^"]+"[^{}]*?"installs":\d+[^{}]*\}')


def skills_sh_page(path):
    html = http_get(f"https://www.skills.sh/{path}") or ""
    text = html.replace('\\\\"', '"').replace('\\"', '"')
    out, seen = [], set()
    for o in SKILL_OBJ.findall(text):
        try:
            d = json.loads(o)
        except ValueError:
            continue
        key = f'{d["source"]}/{d.get("skillId") or d.get("name")}'
        if key in seen:
            continue
        seen.add(key)
        d["key"] = key
        out.append(d)
    return out


def collect_skills_sh(errors):
    try:
        alltime = skills_sh_page("")
        trending = skills_sh_page("trending")
        hot = skills_sh_page("hot")
    except Exception as e:  # noqa: BLE001
        errors.append(f"skills.sh: {e}")
        return [], {}
    snap_date, snap = load_snapshot("skills-sh.json")
    now_map = {d["key"]: d["installs"] for d in alltime}
    trend_map = {d["key"]: d["installs"] for d in trending}
    hot_map = {d["key"]: d.get("change", 0) for d in hot}

    by_source = {}
    for key in set(now_map) | set(trend_map) | set(hot_map):
        source = key.rsplit("/", 1)[0]
        e = by_source.setdefault(source, {"skills": {}, "total": 0, "delta": 0, "estimated": False})
        total = now_map.get(key)
        if snap and total is not None and key in snap.get("skills", {}):
            delta = total - snap["skills"][key]
        else:
            delta = trend_map.get(key, hot_map.get(key, 0))
            e["estimated"] = True
        e["skills"][key.rsplit("/", 1)[1]] = {"installs": total, "delta": delta}
        e["total"] += total or 0
        e["delta"] += max(delta, 0)

    cands = []
    for source, e in by_source.items():
        if source.count("/") != 1:
            continue
        installs = sorted(v["installs"] or 0 for v in e["skills"].values())
        uniform = False
        if len(installs) >= 3:
            for i in range(len(installs) - 2):
                lo, hi = installs[i], installs[i + 2]
                if lo > 500 and (hi - lo) / hi <= 0.02:
                    uniform = True
                    break
        new_on_site = bool(snap) and not any(f"{source}/{s}" in snap.get("skills", {}) for s in e["skills"])
        cands.append({
            "source_type": "skills_sh",
            "new_on_skills_sh": new_on_site,
            "first_seen": snap_date.isoformat() if new_on_site else None,
            "repo": source,
            "metric": "installs",
            "total": e["total"],
            "weekly_delta": e["delta"],
            "estimated": e["estimated"],
            "delta_basis": (f"skills.sh 누적 설치 수 {snap_date} 대비" if not e["estimated"]
                            else "skills.sh 최근 설치(트렌딩) 기준 추정 — 지난주 스냅샷 없음"),
            "skills_sh": {k: v for k, v in sorted(e["skills"].items(), key=lambda kv: -(kv[1]["delta"] or 0))[:8]},
            "flags": ["uniform_installs_bot_suspect"] if uniform else [],
            "popularity_source": f"https://www.skills.sh/{source}",
        })
    save_snapshot("skills-sh.json", {"date": TODAY.isoformat(), "skills": now_map})
    cands.sort(key=lambda c: -c["weekly_delta"])
    return cands[:150], {"skills_sh_snapshot": snap_date.isoformat() if snap_date else None}


# ---------------------------------------------------------------- GitHub search
def collect_github(errors):
    since = (TODAY - dt.timedelta(days=WINDOW_DAYS)).isoformat()
    found = {}
    for q in GITHUB_QUERIES:
        query = f"{q} created:>={since} fork:false"
        url = "search/repositories?" + urllib.parse.urlencode(
            {"q": query, "sort": "stars", "order": "desc", "per_page": 100})
        try:
            res = gh_json(url)
        except Exception as e:  # noqa: BLE001
            errors.append(f"github search '{q}': {e}")
            continue
        for it in (res or {}).get("items", []):
            found[it["full_name"]] = it
        time.sleep(2.5)
    snap_date, snap = load_snapshot("github-stars.json")
    stars_now = {k: v["stargazers_count"] for k, v in found.items()}
    cands = []
    for name, it in found.items():
        created = parse_date(it["created_at"])
        age = max(1, (TODAY - created).days)
        stars = it["stargazers_count"]
        if snap and name in snap.get("repos", {}):
            delta, est, basis = stars - snap["repos"][name], False, f"GitHub 스타 {snap_date} 대비"
        elif snap_date and created >= snap_date:
            delta, est, basis = stars, False, f"{snap_date} 이후 공개 — 받은 스타 전부"
        else:
            delta, est = round(stars * min(1.0, 7 / age)), True
            basis = "추정: 스타 × min(1, 7/공개 후 일수) — 지난주 스냅샷 없음"
        cands.append({
            "source_type": "community",
            "repo": name,
            "metric": "github_stars",
            "total": stars,
            "weekly_delta": delta,
            "estimated": est,
            "delta_basis": basis,
            "flags": [],
            "popularity_source": it["html_url"],
            "_item": it,
        })
    # keep previously tracked repos in the snapshot so growth stays measurable
    merged = dict((snap or {}).get("repos", {}))
    merged.update(stars_now)
    save_snapshot("github-stars.json", {"date": TODAY.isoformat(), "repos": merged})
    cands.sort(key=lambda c: -c["weekly_delta"])
    return cands, {"github_snapshot": snap_date.isoformat() if snap_date else None}


# ---------------------------------------------------------------- official marketplace
def collect_official(errors):
    out = []
    try:
        now_mk = json.loads(raw(OFFICIAL, "main", ".claude-plugin/marketplace.json"))
        since = (NOW - dt.timedelta(days=WINDOW_DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")
        commits = gh_json(f"repos/{OFFICIAL}/commits?sha=main&path=.claude-plugin/marketplace.json&until={since}&per_page=1")
        old_mk = json.loads(raw(OFFICIAL, commits[0]["sha"], ".claude-plugin/marketplace.json")) if commits else {"plugins": []}
        old_names = {p["name"] for p in old_mk["plugins"]}
        stats_commits = gh_json(f"repos/{OFFICIAL}/commits?sha=stats&path=stats/plugin-installs.json&per_page=2") or []
        stats = [json.loads(raw(OFFICIAL, c["sha"], "stats/plugin-installs.json")) for c in stats_commits]
        installs = [{p["plugin"].split("@")[0]: p["unique_installs"] for p in s["plugins"]} for s in stats]
        for p in now_mk["plugins"]:
            if p["name"] in old_names:
                continue
            cur = installs[0].get(p["name"]) if installs else None
            prev = installs[1].get(p["name"], 0) if len(installs) > 1 else None
            out.append({
                "source_type": "official",
                "repo": OFFICIAL,
                "name": p["name"],
                "metric": "installs",
                "total": cur,
                "weekly_delta": (cur - prev) if (cur is not None and prev is not None) else None,
                "estimated": False,
                "delta_basis": "공식 설치 수 파일 최근 두 번(매주 목요일 갱신) 차이",
                "flags": [],
                "released_at": None,
                "description": p.get("description", ""),
                "plugin_ids": [f'{p["name"]}@claude-plugins-official'],
                "install_commands": [f'claude plugin install {p["name"]}@claude-plugins-official'],
                "source_url": f"https://github.com/{OFFICIAL}",
                "popularity_source": "https://claude.com/plugins",
                "is_claude": True,
            })
    except Exception as e:  # noqa: BLE001
        errors.append(f"official: {e}")
    return out


# ---------------------------------------------------------------- repo inspection
def inspect_repo(repo):
    meta = gh_json(f"repos/{repo}")
    if not meta:
        return None
    branch = meta.get("default_branch", "main")
    tree = gh_json(f"repos/{repo}/git/trees/{branch}?recursive=1") or {}
    paths = [t["path"] for t in tree.get("tree", [])]
    skill_files = [p for p in paths if p.endswith("SKILL.md")]
    skill_names = sorted({p.split("/")[-2] if "/" in p else repo.split("/")[1] for p in skill_files})
    info = {
        "description": meta.get("description") or "",
        "created_at": meta["created_at"][:10],
        "stars": meta["stargazers_count"],
        "forks": meta["forks_count"],
        "watchers": meta.get("subscribers_count", 0),
        "open_issues": meta["open_issues_count"],
        "license": (meta.get("license") or {}).get("spdx_id"),
        "topics": meta.get("topics", []),
        "pushed_at": meta["pushed_at"][:10],
        "skill_names": skill_names[:20],
        "plugin_ids": [],
        "has_hooks": False,
        "install_commands": [],
        "file_count": len(paths),
    }
    mk_path = ".claude-plugin/marketplace.json"
    if mk_path in paths:
        try:
            mk = json.loads(raw(repo, branch, mk_path))
            mname = mk.get("name")
            plugins = mk.get("plugins", [])
            for p in plugins[:5]:
                info["plugin_ids"].append(f'{p["name"]}@{mname}')
                src = p.get("source")
                base = src.lstrip("./").rstrip("/") if isinstance(src, str) else ""
                prefix = (base + "/") if base else ""
                if f"{prefix}hooks/hooks.json" in paths:
                    info["has_hooks"] = True
                pj = f"{prefix}.claude-plugin/plugin.json"
                if pj in paths:
                    try:
                        if "hooks" in json.loads(raw(repo, branch, pj)):
                            info["has_hooks"] = True
                    except (ValueError, TypeError):
                        pass
            if mname and info["plugin_ids"]:
                info["install_commands"] = [f"claude plugin marketplace add {repo}"] + [
                    f"claude plugin install {pid}" for pid in info["plugin_ids"][:3]]
        except (ValueError, TypeError, KeyError):
            pass
    if not info["install_commands"] and skill_files:
        info["install_commands"] = [f"npx skills add {repo}"]
    readme = http_get(f"https://raw.githubusercontent.com/{repo}/{branch}/README.md") or ""
    info["readme_excerpt"] = re.sub(r"\s+", " ", readme)[:1500]
    return info


def credibility_flags(info):
    flags = []
    if info["forks"] > info["stars"] and info["stars"] >= 50:
        flags.append("forks_exceed_stars")
    if info["stars"] >= 1000 and info["watchers"] < info["stars"] * 0.002:
        flags.append("very_few_watchers")
    age = (TODAY - dt.date.fromisoformat(info["created_at"])).days
    if age <= WINDOW_DAYS and info["stars"] > 5000 and info["open_issues"] < 5 and info["file_count"] < 15:
        flags.append("viral_but_thin")
    return flags


# ---------------------------------------------------------------- main
def main():
    errors = []
    meta = {}
    sk, m1 = collect_skills_sh(errors)
    gh, m2 = collect_github(errors)
    meta.update(m1)
    meta.update(m2)
    official = collect_official(errors)

    # installs and stars are not comparable: inspect the top of each list, alternating.
    # A repo found in both keeps the skills.sh entry and remembers its GitHub numbers.
    gh_by_repo = {c["repo"]: c for c in gh}
    ranked, seen = [], set()
    for a, b in zip(sk + [None] * len(gh), gh + [None] * len(sk)):
        for c in (a, b):
            if c and c["repo"] not in seen:
                seen.add(c["repo"])
                if c["source_type"] == "skills_sh" and c["repo"] in gh_by_repo:
                    g = gh_by_repo[c["repo"]]
                    c["also"] = {k: g[k] for k in ("source_type", "metric", "total", "weekly_delta", "estimated")}
                ranked.append(c)

    window_start = TODAY - dt.timedelta(days=WINDOW_DAYS)
    final = []
    inspected = 0
    for c in ranked:
        if inspected >= DETAIL_LIMIT * 2:
            break
        try:
            info = inspect_repo(c["repo"])
        except Exception as e:  # noqa: BLE001
            errors.append(f"inspect {c['repo']}: {e}")
            continue
        inspected += 1
        if not info:
            continue
        released = dt.date.fromisoformat(info["created_at"])
        if c.get("new_on_skills_sh"):
            # old repo, but its skills appeared on skills.sh only after last week's snapshot
            released = max(released, dt.date.fromisoformat(c["first_seen"]))
        if released < window_start:
            continue  # not new: existed before the window
        is_claude = bool(info["skill_names"] or info["plugin_ids"])
        c.pop("_item", None)
        c.update({
            "name": c["repo"].split("/")[1],
            "source_url": f"https://github.com/{c['repo']}",
            "released_at": released.isoformat(),
            "repo_created_at": info["created_at"],
            "fresh": (TODAY - released).days <= FRESH_DAYS,
            "is_claude": is_claude,
            "flags": c["flags"] + credibility_flags(info),
            **{k: info[k] for k in ("description", "stars", "forks", "watchers", "open_issues", "license",
                                    "topics", "pushed_at", "skill_names", "plugin_ids", "has_hooks",
                                    "install_commands", "readme_excerpt")},
        })
        final.append(c)
        time.sleep(0.3)

    out = {
        "generated_at": NOW.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "window_start": window_start.isoformat(),
        "fresh_since": (TODAY - dt.timedelta(days=FRESH_DAYS)).isoformat(),
        "snapshots_used": meta,
        "errors": errors,
        "official_new": official,
        "candidates": final,
    }
    with open(os.path.join(DATA, "candidates.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
        f.write("\n")
    prune_snapshots()
    ok = [c for c in final if c["is_claude"] and not c["flags"]]
    print(f"candidates: {len(final)} new in window, {len(ok)} clean Claude items, "
          f"{len(official)} new official; errors: {len(errors)}")
    for e in errors:
        print("  error:", e)


if __name__ == "__main__":
    main()
