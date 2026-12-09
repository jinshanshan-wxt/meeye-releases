#!/usr/bin/env python3
"""Apply new icons to an apktool-decoded Meeye tree.  usage: apply_icons.py <decoded_dir> <new_icons_dir>"""
import sys, re, shutil, os
dec, ni = sys.argv[1], sys.argv[2]
png_map = {  # file in new_icons -> drawable name in pack
 'xiaomi_home':'xiaomi_home',  # t123u: default 米家 recoloured with xiaomi_home_alt's lighter colours (alt unchanged)
 'grok':'grok','grok_bot':'grok_bot','x_twitter':'x_twitter','feiniu':'feiniu','philips_sonicare':'philips_sonicare',
 'termius':'termius','pilinara':'pilinara','venera':'venera','hail':'hail','senplayer':'senplayer','bilibili_white':'bilibili_white',
 'nrfr':'nrfr','eskimo':'eskimo','samsung_game_booster_plus':'samsung_game_booster_plus','deepseek':'deepseek',
 'disney_plus':'disney_plus','meituan':'meituan','meituan_alt':'meituan_alt','google_gemini':'google_gemini','deepseek_alt':'deepseek_alt',
 'genshin_a':'genshin_a','genshin_b':'genshin_b','genshin_c':'genshin_c',
 'v2rayng_new':'v2rayng_new','droid_ify_alt':'droid_ify_alt','samsung_expert_raw':'samsung_expert_raw','nothing_x':'nothing_x','canta':'canta','resplash':'resplash','tiktok':'tiktok','chatgpt':'chatgpt','shenmezhidemai':'shenmezhidemai','flare':'flare','sensor_blocker':'sensor_blocker','sensor_blocker_b':'sensor_blocker_b','didi':'didi','speedtest':'speedtest','youtube':'youtube','google_youtube_music':'google_youtube_music','flare_yellow':'flare_yellow','ting_en':'ting_en','ting_en_old':'ting_en_old','eudic_dictionary':'eudic_dictionary','giffgaff':'giffgaff','yibao':'yibao','yibao_chs':'yibao_chs','apple_music':'apple_music','apple_music_new':'apple_music_new','apple_music_vector':'apple_music_vector','apple_music_pink_new':'apple_music_pink_new','apple_music_red_new':'apple_music_red_new','stop':'stop','petkit':'petkit','samsung_camera':'samsung_camera','samsung_calendar':'samsung_calendar','samsung_calendar_date':'samsung_calendar_date','samsung_calendar_1':'samsung_calendar_1','samsung_calendar_2':'samsung_calendar_2','samsung_calendar_3':'samsung_calendar_3','samsung_calendar_4':'samsung_calendar_4','samsung_calendar_5':'samsung_calendar_5','samsung_calendar_6':'samsung_calendar_6','samsung_calendar_7':'samsung_calendar_7','samsung_calendar_8':'samsung_calendar_8','samsung_calendar_9':'samsung_calendar_9','samsung_calendar_10':'samsung_calendar_10','samsung_calendar_11':'samsung_calendar_11','samsung_calendar_12':'samsung_calendar_12','samsung_calendar_13':'samsung_calendar_13','samsung_calendar_14':'samsung_calendar_14','samsung_calendar_15':'samsung_calendar_15','samsung_calendar_16':'samsung_calendar_16','samsung_calendar_17':'samsung_calendar_17','samsung_calendar_18':'samsung_calendar_18','samsung_calendar_19':'samsung_calendar_19','samsung_calendar_20':'samsung_calendar_20','samsung_calendar_21':'samsung_calendar_21','samsung_calendar_22':'samsung_calendar_22','samsung_calendar_23':'samsung_calendar_23','samsung_calendar_24':'samsung_calendar_24','samsung_calendar_25':'samsung_calendar_25','samsung_calendar_26':'samsung_calendar_26','samsung_calendar_27':'samsung_calendar_27','samsung_calendar_28':'samsung_calendar_28','samsung_calendar_29':'samsung_calendar_29','samsung_calendar_30':'samsung_calendar_30','samsung_calendar_31':'samsung_calendar_31','google_gmail_alt_4':'google_gmail_alt_4','google_gmail':'google_gmail','google_calendar':'google_calendar','google_calendar_bg':'google_calendar_bg','google_calendar_1':'google_calendar_1','google_calendar_2':'google_calendar_2','google_calendar_3':'google_calendar_3','google_calendar_4':'google_calendar_4','google_calendar_5':'google_calendar_5','google_calendar_6':'google_calendar_6','google_calendar_7':'google_calendar_7','google_calendar_8':'google_calendar_8','google_calendar_9':'google_calendar_9','google_calendar_10':'google_calendar_10','google_calendar_11':'google_calendar_11','google_calendar_12':'google_calendar_12','google_calendar_13':'google_calendar_13','google_calendar_14':'google_calendar_14','google_calendar_15':'google_calendar_15','google_calendar_16':'google_calendar_16','google_calendar_17':'google_calendar_17','google_calendar_18':'google_calendar_18','google_calendar_19':'google_calendar_19','google_calendar_20':'google_calendar_20','google_calendar_21':'google_calendar_21','google_calendar_22':'google_calendar_22','google_calendar_23':'google_calendar_23','google_calendar_24':'google_calendar_24','google_calendar_25':'google_calendar_25','google_calendar_26':'google_calendar_26','google_calendar_27':'google_calendar_27','google_calendar_28':'google_calendar_28','google_calendar_29':'google_calendar_29','google_calendar_30':'google_calendar_30','google_calendar_31':'google_calendar_31','google_drive':'google_drive','google_docs':'google_docs','google_sheets':'google_sheets','google_slides':'google_slides','google_meet':'google_meet','google_chat':'google_chat','google_keep':'google_keep','google_tasks':'google_tasks','google_maps':'google_maps','google_home':'google_home','google_voice':'google_voice','notebooklm':'notebooklm', 'samsung_gallery':'samsung_gallery','samsung_reminder':'samsung_reminder', 'samsung_gear':'samsung_gear','samsung_pay':'samsung_pay','samsung_members':'samsung_members','uber':'uber','nfc_uid':'nfc_uid'}
dst = os.path.join(dec,'res','drawable-nodpi'); 
shutil.copy(os.path.join(dst,'google_gemini.png'), os.path.join(dst,'google_gemini_old.png'))  # keep old Gemini as alternate
for _n in ('chatgpt','shenmezhidemai','didi','speedtest','youtube','google_youtube_music','eudic_dictionary','apple_music','samsung_camera','samsung_calendar','google_gmail_alt_4','google_gmail','google_calendar','google_calendar_bg','google_drive','google_docs','google_sheets','google_slides','google_meet','google_chat','google_keep','google_tasks','google_maps','google_home','google_voice','google_calendar_1','google_calendar_2','google_calendar_3','google_calendar_4','google_calendar_5','google_calendar_6','google_calendar_7','google_calendar_8','google_calendar_9','google_calendar_10','google_calendar_11','google_calendar_12','google_calendar_13','google_calendar_14','google_calendar_15','google_calendar_16','google_calendar_17','google_calendar_18','google_calendar_19','google_calendar_20','google_calendar_21','google_calendar_22','google_calendar_23','google_calendar_24','google_calendar_25','google_calendar_26','google_calendar_27','google_calendar_28','google_calendar_29','google_calendar_30','google_calendar_31','samsung_gallery','samsung_reminder','samsung_gear','samsung_pay','samsung_members','uber'):  # keep the pack's original ChatGPT / 什么值得买 as unmapped *_old alternates (copy BEFORE they are overwritten below)
    shutil.copy(os.path.join(dst,_n+'.png'), os.path.join(dst,_n+'_old.png'))

for src, name in png_map.items():
    shutil.copy(os.path.join(ni, src+'.png'), os.path.join(dst, name+'.png'))
snip = open(os.path.join(ni,'appfilter_snippet.xml'),encoding='utf-8').read()
snip = re.sub(r'<!--.*?-->','',snip,flags=re.S)   # keep it lean in the APK
entries = '\n'.join(l for l in snip.splitlines() if l.strip().startswith(('<item','<calendar')))
# duplicates of already-present exact lines (twitter) are harmless but drop them: we re-point existing ones instead
entries = '\n'.join(l for l in entries.splitlines() if 'com.twitter.android' not in l)
dsn = open(os.path.join(ni,'drawable_snippet.xml'),encoding='utf-8').read()
ditems = '\n'.join(l for l in dsn.splitlines() if l.strip().startswith('<item'))
for rel in ('assets/appfilter.xml','res/xml/appfilter.xml'):
    p = os.path.join(dec,rel); s = open(p,encoding='utf-8').read()
    s = re.sub(r'(ComponentInfo\{com\.twitter\.android/[^"]*\}"\s+drawable=")twitter(")', r'\1x_twitter\2', s)
    # Genshin packages -> new illustrated drawable (old genshin_impact stays as alternate); HSR is left on the pack original
    s = re.sub(r'(ComponentInfo\{com\.miHoYo\.(?:Yuanshen|GenshinImpact)/[^"]*\}"\s+drawable=")genshin_impact(")', r'\1genshin_a\2', s)
    # TikTok (com.zhiliaoapp.musically / ugc.trill) used the 'douyin' drawable -> point them at the redesigned 'tiktok'; Douyin (com.ss.android.ugc.aweme) keeps 'douyin'
    s = re.sub(r'(ComponentInfo\{com\.(?:zhiliaoapp\.musically|ss\.android\.ugc\.trill)/com\.ss\.android\.ugc\.aweme\.splash\.SplashActivity\}"\s+drawable=")douyin(")', r'\1tiktok\2', s)
    s = re.sub(r'(ComponentInfo\{com\.bilibili\.app\.in/[^"]*\}"\s+drawable=")bilibili(")', r'\1bilibili_white\2', s)
    # t115u: Clash Meta -> the pack's Clash blue cat (drawable 'clash'); our clash_meta drawings removed
    s = re.sub(r'(ComponentInfo\{com\.github\.metacubex\.clash\.meta/[^"}]*\}"\s+drawable=")clash_meta(")', r'\1clash\2', s)
    s = s.replace('</resources>', entries + '\n</resources>')
    # t59u: launchers / theme tools that match by PACKAGE take the first row of a package. Google's first row was the
    # Weather activity (google_weather_activity), so the Google app showed the weather icon. Move the launcher row up.
    # t78u batch 16: Google Meet lives in the old Duo package (tachyon).
    # Launchers that open MainActivity were getting the Duo icon; point it at google_meet.
    # MainActivitySecondLauncher is already google_meet. Keep google_duo only on true Duo rows.
    s = re.sub(
        r'(ComponentInfo\{com\.google\.android\.apps\.tachyon/com\.google\.android\.apps\.tachyon\.MainActivity\}"\s+drawable=")google_duo(")',
        r'\1google_meet\2', s)
    # t87u: Samsung Notes fully reverted — keep pack mapping to stock_notes; no samsung_notes drawable.
    # t107u: Samsung Settings fully reverted — com.android.settings stays on stock_settings_alt_2
    # (pack original); no new drawable, no MOVE_FIRST. t107u Clock and t108u Translate also
    # fully reverted to pack originals (no *_old).
    # uber drawable is also used by DiDi Echo — keep that Chinese app on the pack original (国内的都不做).
    s = re.sub(
        r'(ComponentInfo\{com\.didi\.echo/[^"]+\}"\s+drawable=")uber(")',
        r'\1uber_old\2', s)
    for comp in ('com.google.android.googlequicksearchbox/com.google.android.googlequicksearchbox.SearchActivity',):
        pkg = comp.split('/')[0]
        lines = s.split('\n'); idx = [i for i,l in enumerate(lines) if 'ComponentInfo{'+comp+'}' in l]
        first = next(i for i,l in enumerate(lines) if '<item' in l and 'ComponentInfo{'+pkg+'/' in l)
        assert idx, comp
        if idx[0] > first:
            row = lines.pop(idx[0]); lines.insert(first, row); s = '\n'.join(lines)
    open(p,'w',encoding='utf-8').write(s)
for rel in ('assets/drawable.xml','res/xml/drawable.xml'):
    p = os.path.join(dec,rel); s = open(p,encoding='utf-8').read()
    s = s.replace('<category title="Latest">', '<category title="Latest">\n'+ditems, 1)
    open(p,'w',encoding='utf-8').write(s)
print('applied')
