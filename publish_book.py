"""Upload one book's chapter MP3s to its GitHub Release and update the feed.   python3 publish_book.py NN <folder>

<folder> is what copy_book.py made on the Mac (AngelStudio/feed-copies/bookNN): chNN.mp3, cover.jpg, chapters.tsv,
title.txt. The MP3s go to the release "bookNN" (made if missing; a chapter already there is replaced), the rest and
files.tsv (bytes, seconds, sha1 per chapter - the feed's ?v= changes when a file changes, so podcast apps fetch it
again) go to audio/bookNN/, then build_feed.py runs. Commit and push afterwards. Needs gh and ffprobe."""
import glob, hashlib, os, re, shutil, subprocess, sys
REPO = "mpah21976/harlow-audiobooks"
n, src = int(sys.argv[1]), sys.argv[2]
tag, dst = f"book{n:02d}", f"audio/book{n:02d}"
mp3s = sorted(glob.glob(os.path.join(src, "ch[0-9][0-9].mp3")))
if not mp3s:
    sys.exit(f"no chNN.mp3 in {src}")
title = open(os.path.join(src, "title.txt")).read().strip()
if subprocess.run(["gh", "release", "view", tag, "-R", REPO], capture_output=True).returncode != 0:
    subprocess.run(["gh", "release", "create", tag, "-R", REPO, "--title", f"Book {n}: {title}",
                    "--notes", f"Chapter audio for the podcast feed (Book {n} of the Harlow Home Care Mysteries)."], check=True)
for i in range(0, len(mp3s), 10):                      # a few at a time: long uploads through the proxy
    subprocess.run(["gh", "release", "upload", tag, "-R", REPO, "--clobber", *mp3s[i:i + 10]], check=True)
os.makedirs(dst, exist_ok=True)
rows = ["# chapter\tbytes\tseconds\tsha1"]
for f in mp3s:
    c = int(re.search(r"ch(\d+)", os.path.basename(f)).group(1))
    secs = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                          capture_output=True, text=True).stdout.strip()
    rows.append(f"{c}\t{os.path.getsize(f)}\t{float(secs):.2f}\t{hashlib.sha1(open(f, 'rb').read()).hexdigest()}")
open(os.path.join(dst, "files.tsv"), "w").write("\n".join(rows) + "\n")
for x in ("cover.jpg", "chapters.tsv", "title.txt"):
    if os.path.exists(os.path.join(src, x)):
        shutil.copy(os.path.join(src, x), os.path.join(dst, x))
subprocess.run([sys.executable, "build_feed.py"], check=True)
print(f"Book {n}: {len(mp3s)} chapters on release {tag}")
