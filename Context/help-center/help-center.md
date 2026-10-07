# Help center

> Template. Optional: fill this only if the product has a public help center, a documentation site, or a single FAQ or support page, or if the owner has exported the key articles from a help center behind a login. This file answers: where is the product documented, and how does Claude fetch an article to check product behaviour? It opens with a summary paragraph that should be enough for most tasks on its own. Set `help_center_url` in `pos.config.json` to the same address when it is public; leave it empty for exported articles. Delete this note once the file is filled.

<Summary paragraph, two or three sentences: where the documentation is (a help center, one FAQ page, or a local folder of exported articles), how it is organised (by product area, by role), and which parts are current and which describe retired products.>

## How to find an article

<Pick the method that works for your documentation and describe it in two or three steps. For a full help center, in order of preference:>

- **An index file.** Keep `Context/help-center/index.md` (or `.json`) listing article title, product area, and URL, one per line. Claude greps it for the topic, then fetches the URL. Ask Claude to build the index from the help center's sitemap (usually `<help-center-url>/sitemap.xml`) and refresh it when releases add articles.
- **The help center's search.** If the platform exposes a search URL or API, give its pattern here, for example `<help-center-url>/search?query=<terms>`.
- **The sitemap directly.** Fetch the sitemap and match on the URL slug.

<For anything smaller or private:>

- **A single FAQ or support page.** Give its URL here. Claude fetches the whole page and searches it for the topic; no index is needed. List any other pages customers read for product facts, such as a manual PDF or a store listing, the same way, one URL per line.
- **Exported articles, for a help center behind a login.** Export or paste the key articles into `Context/help-center/articles/`, one file per article named by its title, each starting with its source URL and the date exported. Claude greps that folder instead of fetching. Leave `help_center_url` empty, and re-export when releases change the articles.

## How to fetch an article

Use `curl -sL <url>`. Help center links commonly redirect, and without `-L` the fetch returns nothing. If an article loads its content with JavaScript and the fetch returns an empty shell, note the workaround here (an API endpoint or a print view). Exported articles are read from the folder, not fetched.

## Which articles to trust

<Areas or article sets that describe retired products or old versions, and which version to default to when a topic exists for more than one.>
