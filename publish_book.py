"""Bring one or more books' files.tsv (and cover/chapters/title) from the Mac's feed-copies into audio/bookNN/ and
rebuild the feed.   python3 publish_book.py <feed-copies folder> [NN NN ...]   (no numbers = every book there)

Since 2026-12-10 the MP3s are uploaded to Cloudflare R2 on the Mac by "Publish podcast.command" (r2_upload.py), which
also writes bookNN/files.tsv (bytes, seconds, sha1 per chapter - the feed's ?v= changes when a file changes, so
podcast apps fetch it again). This script only copies those small files here and runs build_feed.py.
Commit and push afterwards."""
import glob, os, shutil, subprocess, sys
src = sys.argv[1]
nums = [int(a) for a in sys.argv[2:]] or sorted(int(os.path.basename(d)[4:]) for d in glob.glob(os.path.join(src, "book[0-9][0-9]")))
for n in nums:
    s, dst = os.path.join(src, f"book{n:02d}"), f"audio/book{n:02d}"
    if not os.path.exists(os.path.join(s, "files.tsv")):
        sys.exit(f"book{n:02d} has no files.tsv - run Publish podcast.command on the Mac first")
    os.makedirs(dst, exist_ok=True)
    for x in ("files.tsv", "cover.jpg", "chapters.tsv", "title.txt"):
        if os.path.exists(os.path.join(s, x)):
            shutil.copy(os.path.join(s, x), os.path.join(dst, x))
    print(f"book{n:02d} copied")
subprocess.run([sys.executable, "build_feed.py"], check=True)
