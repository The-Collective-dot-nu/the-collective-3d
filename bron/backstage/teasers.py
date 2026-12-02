# Adds the public previews ("teaser") to the existing site/backstage.json without its readable source (content.json):
# it decrypts each text with the password, keeps the encrypted box exactly as it is, and writes its first words next to it.
#   BACKSTAGE_PASSWORD=... python3 bron/backstage/teasers.py      -> site/backstage.json (then run bron/build.py)
# encrypt.py writes the same previews when the texts are encrypted afresh; this script is for when only the password is at hand.
import json, os, sys, base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE)); OUT = os.path.join(REPO, "site", "backstage.json")
pw = os.environ.get("BACKSTAGE_PASSWORD") or sys.exit("set BACKSTAGE_PASSWORD")
f = json.load(open(OUT)); d64 = base64.b64decode
key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=d64(f["salt"]), iterations=f["iter"]).derive(pw.encode())
open_box = lambda box: json.loads(AESGCM(key).decrypt(d64(box["iv"]), d64(box["data"]), None))
try: open_box(f["check"])
except Exception: sys.exit("wrong password")
TEASER_WORDS = 60   # keep equal to encrypt.py
def teaser(v): words = " ".join(v.get("paras", [])).split(); return " ".join(words[:TEASER_WORDS]) + (" …" if len(words) > TEASER_WORDS else "")
for k, box in f["items"].items(): box["teaser"] = teaser(open_box(box))
json.dump(f, open(OUT, "w")); print("site/backstage.json:", len(f["items"]), "previews added")
