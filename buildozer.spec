[app]
title = Советский двор
package.name = sovietyard
package.domain = org.example
source.dir = .
source.include_exts = py, png, jpg, jpeg, wav, ogg, ttf
version = 1.0.0
requirements = python3, pygame
orientation = portrait
fullscreen = 1

# Android build settings
android.api = 35
android.minapi = 23
android.ndk = 28b
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

# SDL2 is required by pygame on Android
p4a.bootstrap = sdl2
p4a.branch = stable

[buildozer]
log_level = 2
warn_on_root = 1

