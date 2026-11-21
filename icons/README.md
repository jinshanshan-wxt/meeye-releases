# New Meeye-style icons
PNG = native 192x192 RGBA (pack's own squircle mask, rim overlay and outer shadow reused from the APK; glyph shadow/gradients fitted to the pack).
SVG = editable source (squircle + gradients + glyph; outer-shadow/rim are approximations, see PNG for the exact render). 
Drawable names: grok grok_bot x_twitter feiniu philips_sonicare termius pilinara venera hail senplayer nrfr eskimo samsung_game_booster_plus deepseek bilibili_white (new);
disney_plus meituan (replaced in place); genshin_a genshin_b genshin_c (new, pick one; a is mapped; original pack genshin_impact kept as alt; HSR left as in the pack); deepseek_alt meituan_alt (extra options); google_gemini replaced in place (old copy = google_gemini_old).

Later batches: canta (new); samsung_expert_raw nothing_x resplash tiktok chatgpt shenmezhidemai replace the pack drawables in place (apps already mapped there; chatgpt_old and shenmezhidemai_old keep the pack originals, unmapped; TikTok packages are re-pointed from douyin to tiktok); v2rayng_new droid_ify_alt are extra options (not mapped, listed in drawable.xml). The pack's own v2rayng stays the main v2rayNG icon, with the com.v2ray.ang / com.v2ray.ang.fdroid ui.main.MainActivity mappings added.

`svg_render_check/` is an SVG raster comparison only; those PNGs are not packed.
Rebuild: scripts/rebuild.sh <orig.apk> icons out.apk  (apktool d -> scripts/apply_icons.py -> apktool b --use-aapt2 -> zipalign -> apksigner). CI runs that same script. See the repo README.

Batch 12: flare (new, iOS AppIcon_white style; flare_yellow = iOS AppIcon_yellow, extra, not mapped), sensor_blocker (new, original design; sensor_blocker_b = white-base extra, not mapped). didi and speedtest replace the pack drawables in place, using the pack's own artwork recoloured to the official palettes (tools/design/recolor_pack.py); youtube and google_youtube_music are redrawn from the official red icons on white. Pack originals are kept as didi_old, speedtest_old, youtube_old and google_youtube_music_old (listed in drawable.xml, not mapped). x_twitter, grok and grok_bot share one black base and glyph tint. didi and speedtest have no SVG source (raster recolour).

ting_en (new): 每日英语听力, Google Play build com.qianyan2.ting.en / com.eusoft.ting.ui.v2.TabActivityV2 (verified from the APK manifest). Official dial art unaltered, placed in the Meeye squircle (tools/design/ting_icon.py); raster only, no SVG.
