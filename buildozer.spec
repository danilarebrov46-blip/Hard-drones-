[app]

title = Hard drones
package.name = sovetskiydvor
package.domain = org.danilarebrov

source.dir = .
source.include_exts = py,png,jpg,jpeg,wav,ogg,ttf,mp3
source.exclude_dirs = .git,.github,bin,.buildozer

version = 1.0.0

requirements = python3,pygame

orientation = portrait
fullscreen = 1

android.api = 34
android.minapi = 23
android.ndk = 25b
android.ndk_api = 23

android.archs = arm64-v8a, armeabi-v7a

android.accept_sdk_license = True

p4a.bootstrap = sdl2

[buildozer]

log_level = 2
warn_on_root = 1
