
[app]
title = Советский двор
package.name = sovietyard
package.domain = org.example

source.dir = .
source.include_exts = py,png,jpg,jpeg,wav,ogg,ttf,mp3
source.exclude_dirs = .git,.github,bin,.buildozer

version = 1.0.0
requirements = python3,pygame

orientation = portrait
fullscreen = 1

android.api = 35
android.minapi = 23
android.ndk = 28b
android.ndk_api = 23
android.archs = arm64-v8a, armeabi-v7a

android.accept_sdk_license = True
android.skip_update = True

p4a.bootstrap = sdl2
p4a.branch = v2024.01.21

[buildozer]
log_level = 2
warn_on_root = 1
