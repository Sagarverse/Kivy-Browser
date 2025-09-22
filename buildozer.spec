[app]
title = KivyBrowser
package.name = kivybrowser
package.domain = org.kivybrowser
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3,kivy,pyjnius
orientation = portrait
fullscreen = 0

[buildozer]
log_level = 2
warn_on_root = 1

android.api = 30
android.minapi = 21
android.sdk = 28
android.ndk = 19c
android.arch = armeabi-v7a
android.permissions = INTERNET,CAMERA,RECORD_AUDIO,ACCESS_FINE_LOCATION,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE

# Add this to allow the WebView to function correctly
android.manifest.application.usesCleartextTraffic = true

# Set the theme to ensure proper UI rendering
android.theme = @android:style/Theme.Material.Light.NoActionBar