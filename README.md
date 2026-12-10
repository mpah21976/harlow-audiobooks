# Harlow Home Care Mysteries audiobooks (feed)

Podcast feed: https://raw.githubusercontent.com/mpah21976/harlow-audiobooks/main/feed.xml

**Since 2026-12-10 the chapter audio is on Cloudflare R2** (Martin's personal Cloudflare account, bucket
`harlow-audiobooks`, public address https://pub-972d56227f3c4c5c9119ed618a30dc51.r2.dev/bookNN/chNN.mp3).
Do not upload chapters to GitHub Releases any more. GitHub's release links expire and are labelled as generic
downloads, which made podcast apps stop after every chapter. The old releases are kept only as a backup.

To add or fix a book:
1. On the Mac, `copy_book.py NN "Title"` in /Volumes/LaCie/AngelStudio/feed-copies makes the podcast copies.
2. Martin double-clicks **Publish podcast.command** in that folder (or `bash "Publish podcast.command" NN`). It
   uploads changed files to R2 (`r2_upload.py`, key in `.r2-credentials`) and writes `bookNN/files.tsv`.
   Uploads must run on the Mac: Claude's sandboxes can't reach R2.
3. In this repo: `python3 publish_book.py <feed-copies folder> NN` copies files.tsv etc. into audio/bookNN/ and
   rebuilds feed.xml. Commit and push.
