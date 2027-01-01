# Blog

![](images/Blog_System.png)

## What is it?
It's a,
- System to write and publish blog posts.
- Collection of all notes and resources.
- Scratchpad to craft future posts.

## Tools
- Markdown
- HTML
- Shell
- Jekyll
- Python3


## Drafting and Publishing

Posts live under `blogposts/<slug>/<slug>.md` (with images in `blogposts/<slug>/images/`). Drafts and published posts both use `main`—no `draft/` branches or PRs are required.

### 1. Create a New Post
Run the local scaffold script:

```bash
./initpost.sh <slug>
```

This creates `blogposts/<slug>/<slug>.md` with `draft: true` in the front matter and an `images/` folder.

### 2. Write & Iterate as a Draft

1. Edit `blogposts/<slug>/<slug>.md` and add screenshots to `blogposts/<slug>/images/`.
2. Keep `draft: true` in front matter while iterating.
3. Commit and push to `main`:

```bash
git add blogposts/<slug>
git commit -m "draft: <slug>"
git push origin main
```

4. GitHub Actions (`sync.yml`) detects the changed folder, creates or updates the Blogger draft, and (if configured to write back) records the Blogger `post` ID in front matter.

### 3. Publish a Post

1. Set `draft: false` in `blogposts/<slug>/<slug>.md` (and confirm `title` and `labels`).
2. Commit and push to `main`:

```bash
git add blogposts/<slug>
git commit -m "publish: <slug>"
git push origin main
```

### 4. Re-Sync a Single Post Manually

To re-sync one post without a code edit:

1. Open **Actions → Sync Blog Posts → Run workflow**.
2. Enter `post_path` (for example, `blogposts/<slug>/<slug>.md` or `blogposts/<slug>`).
3. Run the workflow.

## Refresh Token

`pip` and `python3` are likely pointing to different Python environments (very common on macOS with Conda's `(base)` environment active). Using `python3 -m pip` guarantees the package installs into the exact interpreter running your script.

1. **Install the package directly into your active `python3` environment:**
```bash
python3 -m pip install google-auth-oauthlib

```


*Verification:* The output ends with `Successfully installed google-auth-oauthlib-...` (or `Requirement already satisfied`).
2. **Verify the module is now visible to `python3`:**
```bash
python3 -c "import google_auth_oauthlib; print('OK')"

```


*Verification:* The terminal prints `OK` with no errors.
3. **Run the refresh script again:**
```bash
CLIENT_ID="your-client-id" CLIENT_SECRET="your-client-secret" python3 refresh_token.py

```

*Verification:* Your browser opens to the Google sign-in/consent screen, and afterward the terminal prints `Saved valid token to token.json`.

4. Copy and update secret in repository settings

```python
python3 -m json.tool token.json > /dev/null && pbcopy < token.json && echo "Copied valid JSON"
```