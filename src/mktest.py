# Fonts are now self-hosted under /assets/fonts, so the pages test as they are. Kept for the test scripts that still open test-*.html.
import glob, shutil
for f in glob.glob('*.html'):
    if f.startswith('test-'): continue
    shutil.copy(f, 'test-' + f)
