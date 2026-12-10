from pathlib import Path

root = Path("moonlight-src/app/src/main/res/values-v21")
styles = root / "styles.xml"
text = styles.read_text(encoding="utf-8")
needle = '        <item name="android:navigationBarColor">#212121</item>'
replacement = '''        <item name="android:navigationBarColor">#160D24</item>
        <item name="android:statusBarColor">#160D24</item>
        <item name="android:colorAccent">#B56CFF</item>
        <item name="android:windowLightStatusBar">false</item>'''
if needle not in text:
    raise SystemExit("Expected Android 21 theme entry not found; refusing unsafe patch")
text = text.replace(needle, replacement, 1)
styles.write_text(text, encoding="utf-8")

colors = root.parent / "colors.xml"
colors.write_text('''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="purple_primary">#7B2CBF</color>
    <color name="purple_accent">#B56CFF</color>
    <color name="purple_deep">#160D24</color>
</resources>
''', encoding="utf-8")

gradle = Path("moonlight-src/app/build.gradle")
gtext = gradle.read_text(encoding="utf-8")
old = 'resValue "string", "app_label", "Moonlight (Debug)"'
new = 'resValue "string", "app_label", "Moonlight Purple (Debug)"'
if old not in gtext:
    raise SystemExit("Expected debug app label not found; refusing unsafe patch")
gradle.write_text(gtext.replace(old, new, 1), encoding="utf-8")
print("Applied Moonlight Purple Edition theme and debug app label")
