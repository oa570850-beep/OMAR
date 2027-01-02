# Hayal Dünyası art (banner 2560x1440, avatar 800x800, watermark 150x150)

`art.js` and `art.html` render the banner and avatar. They import the clay modules of
`projects/ruya-saticisi` (branch `claude/serene-curie-a31apt`): copy both files into that folder,
run `npm install`, then render `art.html` with headless Chromium (`api.draw()` returns both images).
