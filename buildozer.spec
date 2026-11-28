
[app]

android.sdk_path = /usr/local/lib/android/sdk
android.accept_sdk_license = True
android.skip_update = False

title = MISTY AI
package.name = mistyai
package.domain = org.misty

source.dir = .
source.include_exts = py,json

version = 1.0

requirements = python3,kivy,requests

orientation = portrait
fullscreen = 0

android.permissions = INTERNET

android.api = 35
android.minapi = 23
android.archs = arm64-v8a

[buildozer]
android.accept_sdk_license = True
android.skip_update = False
log_level = 2
warn_on_root = 1
