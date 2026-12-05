# billh.art — local-first archive

Svelte 5 + SvelteKit 3 + MDsveX, with a static GitHub Pages build and Sveltia CMS. The original Publii stylesheet, fonts, artwork, split-screen layout, and nine page slugs are retained. The archive and tag graph are additions.

## Double-click launchers

Open this project folder in Finder (the folder above `build/`) and double-click:

| Launcher | What it does |
| --- | --- |
| `Launch Preview.command` | Opens the most recent production build at http://127.0.0.1:4173/. Run Build Site first if you have changed content. |
| `Launch CMS.command` | Starts the development server and opens http://127.0.0.1:5173/admin/index.html in Chrome, Edge, Brave or Chromium. Choose **Work with Local Repository**, then select this project folder. |
| `Build Site.command` | Runs Svelte checks, JavaScript tests, Python tests when `.venv` is present, then builds and verifies output links and size. |
| `Build and Deploy.command` | Builds and verifies, then pushes the committed current `master` or `main` branch to GitHub. GitHub Actions handles deployment. |

Keep a launcher’s Terminal window open while using its server. Press Control-C there to stop it. If the same site is already running on that port, the launcher opens the existing server. After rebuilding, stop and relaunch any production preview so it loads the new asset manifest. The CMS development server updates as you save files.

Build and Deploy requires a clean working tree, the intended `origin`, and GitHub authentication. It refuses the migration branch and detached HEAD; review and merge the migration before switching to production. It never creates commits, merges branches, or force-pushes. GitHub Pages must be configured to use **GitHub Actions**. A successful push queues deployment when new commits arrive; the script links to Actions so you can verify success. A push with no new commits does not redeploy.

Terminal equivalents, from this folder:

```sh
npm run site:preview
npm run cms
npm run site:build
npm run deploy
```

Preview and CMS accept `-- --no-open` and `-- --port NUMBER`. To inspect actions without running them, append `-- --dry-run`.

### Credentials and AI access

Local preview, local CMS editing, builds, existing Vimeo embeds, and public Vimeo metadata sync need no account credentials. The CMS script is loaded from a CDN, so its first load still requires internet access.

GitHub write authentication is needed for remote pushes/deployment. Configure it through GitHub Desktop, GitHub CLI (`gh auth login` and `gh auth setup-git`), or an SSH key used by this repository’s remote. Do not put tokens in scripts or commit them. For the initial push that adds `.github/workflows/deploy.yml`, your authentication must also allow workflow changes; a fine-grained token needs Contents and Workflows write access to this repository. A GitHub website login alone does not authenticate terminal Git.

Sveltia’s **Sign In with GitHub** uses the Bill Hart Sveltia CMS GitHub App. **Sign In Using Access Token** is also available and needs repository Contents read/write. Both are separate from terminal Git authentication. Local folder editing saves to disk without a GitHub sign-in.

Private/restricted Vimeo metadata or account operations would require appropriate Vimeo authentication, but none is needed for the imported public videos.

Sveltia’s [Working with AI documentation](https://sveltiacms.app/en/docs/working-with-ai) currently says it has no MCP server. It offers an Agent Skill and `llms.txt`. [Svelte’s official MCP server](https://svelte.dev/docs/ai/overview) is a separate development assistant, not a content-management API. The content here is ordinary Markdown and YAML that can be edited directly by an agent with filesystem access.

## Run

Use Node 22.17 or newer:

```sh
npm ci
npm run dev
```

Open http://localhost:5173/. Browse `/works/`, `/explore/`, and `/admin/`.

To view the production build, run this from the project root (the folder above `build/`):

```sh
npm run preview -- --port 4173
```

Then open http://127.0.0.1:4173/ in your browser. Keep the terminal running while browsing. Opening `build/index.html` directly as a `file://` URL is unsupported: `/media/...` and `/assets/...` resolve against the filesystem root, and browser security can block JavaScript modules. The site is static but still needs to be served over HTTP, just as GitHub Pages serves it.

An empty `build-link-report.json` (`[]`) means the verifier found no missing local link targets in the build. It checks files using website URL rules; it does not test browsing via `file://`.


```sh
npm run check
npm test
npm run build
npm run verify
```

The generated `build/` is a standalone static site. No database, PHP server, or runtime API is required. `build-link-report.json` records missing local targets. Original archive files and databases never enter the deployed site.

## Edit

Use Chromium for Sveltia's local folder workflow. Open `/admin/`, choose the local repository option and select **this project root**, containing `src/` and `static/`. Save Markdown in `src/content/works/`; media uploads go to `static/media/uploads/`. The editor does not automatically push local edits.

Use **Sign In with GitHub** at the [live CMS](https://billh.art/admin/). Published edits commit to `master` in `billhart/billhart.github.io` and trigger the Pages deployment. The GitHub App is scoped to that repository with Contents read/write and Metadata read. Its callback uses the [Sveltia CMS Authenticator](https://github.com/sveltia/sveltia-cms-auth) Worker identified by `backend.base_url` in `static/admin/config.yml`. The Worker accepts `billh.art` and stores `GITHUB_CLIENT_SECRET` as a Cloudflare secret.

When adding media, match the site’s existing formats, image sizing, captions, and players where practical. For site-hosted video, default to H.265 MP4 and the shared archive player. Keep a local copy for preview and serve the published video through R2.

Use **Featured image** (`featured_image` in Markdown) to choose the background artwork for a post. If omitted, the first local Markdown image in the body is used. Put body images on their own lines with a blank line between images, and provide descriptive alt text. Standalone images and linked image thumbnails stack with consistent spacing. Large images fill the text column, and smaller ones keep their original size.

Keep a work’s stills, video documentation, and screen captures on its main article. When merging entries, add the retired slugs to `src/lib/server/work-redirects.json` so old links reach the main article. Keep existing `video-map.json` keys for archived clips embedded in the article.

Keep the author’s original wording when consolidating pages. Trim repeated phrases and keep unique details and credits with the relevant media.

Set `vimeo_id` to add a click-to-load Vimeo player with `dnt=1`. Existing imported `<VimeoEmbed />` components are retained. `video_file` accepts a root-relative media path or hosted HTTPS URL. `archive_video` preserves the original Drupal path; it is not a playable URL. Videos without an online copy are identified on their pages.

## Repeat the migration

Python 3.11+ is required. The supplied source directories are read-only inputs. Defaults locate them next to this project.

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/migrate_all.py
.venv/bin/python -m unittest discover -s tests -p 'test_*.py'
```

Alternative inputs:

```sh
.venv/bin/python scripts/migrate_all.py \
  --publii /path/to/publii-export \
  --sql /path/to/drupal-backup.sql \
  --media /path/to/drupal-files \
  --vimeo /path/to/vimeo.json
```

Unzip a media archive before passing its `files/` directory. The SQL reader handles schema-qualified MySQL extended INSERTs, escaping, and explicit column lists without executing SQL. It reads only content, taxonomy, image, video and attachment tables. It supports body text in `node` or `node_revisions`, uses the active revision, and excludes unpublished nodes. The supplied dump is Drupal 6-era, not Drupal 4.

Publii is read from the public export. Matching Publii/Drupal titles retain the Publii slug and preserve differing archive prose in a dated section. Separate Drupal records with the same title remain separate. Vimeo matches exact normalized titles, embedded video URLs, or reviewed mappings in `vimeo-matches.json`. The latter resolves the verified “DIaletic Seepage” spelling difference. Other near-matches are not guessed. A blank original title gets an explicit archive-entry title.

`migration-manifest.json` tracks generated file hashes. Reruns update unchanged imports, preserve locally edited entries and report conflicts. Stale generated entries are removed only if their hash is unchanged. Back up the project before changing migration rules. `migration-report.json` records counts, missing source media, pending videos, and conflicts.

## Vimeo metadata

```sh
mkdir -p sources
.venv/bin/yt-dlp --flat-playlist -J https://vimeo.com/billhart > sources/vimeo.json
.venv/bin/python scripts/sync_vimeo.py sources/vimeo.json
.venv/bin/python scripts/migrate_all.py
```

Public oEmbed enriches the playlist with descriptions, upload dates and thumbnail URLs. No video downloads or private account access are used. Tags are retained when supplied by a richer Vimeo export; oEmbed does not supply tags. A normalized public metadata snapshot is committed as `sources/vimeo.json` so reruns retain the Vimeo records. Thumbnail URLs remain in this snapshot; the current site uses local artwork and Drupal video posters. Vimeo upload dates are not asserted to be artwork creation dates.

## Archive video copies

27 local archive videos have H.265/HEVC MP4 web copies, tagged `hvc1` with fast-start metadata. Every file is below 90 MB. The original recordings are unchanged. See [VIDEO-ENCODING.md](VIDEO-ENCODING.md) for sizes and validation results. A separate local `VIDEO-INVENTORY.md` links to the original source files.

`video-map.json` connects each web copy to its work and is applied by every migration run. The map is checked in. Keep the MP4 copies in `static/media/video/` on your Mac for the existing preview and CMS development servers. A new checkout needs local copies from the adjacent `compressed-videos-h265/web/` folder or the published R2 bucket. Matched Vimeo works retain their Vimeo player and link to the archived copy when available.

To repeat conversion from an explicit source inventory, with FFmpeg installed:

```sh
.venv/bin/python scripts/compress_videos.py --inventory /path/to/source-inventory.json --output /path/to/web-copies
.venv/bin/python scripts/attach_compressed_videos.py /path/to/web-copies/compression-report.json
.venv/bin/python scripts/migrate_all.py
```

The default encoder is macOS `hevc_videotoolbox`; `--encoder libx265` uses the software encoder. Both preserve source frame timestamps. Odd dimensions receive a one-pixel black border, without rescaling. The batch is resumable and verifies codec, frame count/timestamps, audio presence, dimensions, duration, size, and a full decode. It restores the final-frame hold of variable-rate footage. Files with pre-existing unverified output names are not overwritten.

One source image token (`wysiwyg_imageupload:58`, in “Some initial gallery installation models”) points to no image record. The old HTML mirror is also broken at that location. It remains identified as unavailable instead of inventing an image.

## GitHub Pages deployment

The nine linked zoomable prints use a local copy of OpenSeadragon and AVIF tiles at the original pixel dimensions. Their viewer pages keep their archived URLs and survive migration reruns. To regenerate the tiles from the original JPEG archive, install Pillow with AVIF support and run `python scripts/restore_zoomable_prints.py`. Then run the build and link checks to confirm the result still fits on GitHub Pages.

The workflow builds on pushes to `master` or `main` and publishes `build-pages/`. That build uses `https://media.billh.art/media/video/` for the mapped MP4s and omits the local archive video directory. It verifies each published video with an HTTPS byte-range request before deploying. The regular `npm run build` and Launch Preview still use local MP4s and `build/`. The site domain remains `billh.art` and the repository uses `master`.

### Set up and populate R2

1. Enable R2 in the Cloudflare account that will manage DNS for `billh.art`. Create a **Standard** bucket named `billhart-media`, using the default jurisdiction. Add `media.billh.art` under **Settings → Custom Domains** on the bucket once the zone is active. Preserve the GitHub Pages records and DNS verification records when changing nameservers. The current MX records point to Namecheap free email forwarding, which depends on Namecheap DNS. If you use that forwarding, record your aliases and destinations and arrange replacement forwarding before switching nameservers. [Cloudflare custom-domain setup](https://developers.cloudflare.com/r2/buckets/public-buckets/#add-your-domain-to-cloudflare) · [Namecheap forwarding requirements](https://www.namecheap.com/support/knowledgebase/article.aspx/308/2214/how-to-set-up-free-email-forwarding/)
2. Create an R2 **Object Read & Write** token scoped to `billhart-media`, with a short expiry if available. Keep the Access Key ID and Secret Access Key for the hidden Terminal prompts. For the first prompt, use **Copy account ID** in the Cloudflare dashboard search. [R2 S3 credentials](https://developers.cloudflare.com/r2/api/tokens/) · [Find your Cloudflare Account ID](https://developers.cloudflare.com/fundamentals/account/find-account-and-zone-ids/#copy-your-account-id)
3. From this directory, run the upload command in your own Terminal. You can do this as soon as the bucket exists. It validates the local files and copies them to the `media/video/` prefix. It can resume a partial upload and refuses to overwrite a different object under an existing key.

```sh
.venv/bin/python -m pip install boto3  # if not installed in the project environment
.venv/bin/python scripts/upload_archive_videos.py --upload
```

After upload and once the bucket’s custom domain is **Active**, run `npm run media:check`. The Pages workflow uses public read access at the media hostname.

1. Review the R2 migration branch and verify that `npm run media:check` passes.
2. In repository **Settings → Pages**, select **GitHub Actions** as the build source before merging the migration into `master`.
3. Verify the Pages deployment, custom domain and video playback.

The migration script never deploys, changes DNS, or pushes Git commits. Review this branch before replacing the live site. Legacy `/node/<nid>/`, Drupal aliases, and Publii `/tag/<tag>/` URLs have static redirect pages. Unknown URLs receive a real 404.
