[app]

title = Calculadora
package.name = calculadora
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas
source.exclude_dirs = .git,.buildozer,bin,venv,.venv,__pycache__
version = 1.0.0
requirements = python3,kivy==2.3.1,kivymd==1.2.0
orientation = portrait
fullscreen = 0

android.api = 35
android.minapi = 23
android.build_tools_version = 35.0.0
android.ndk = 25b
android.archs = arm64-v8a
android.accept_sdk_license = True

[buildozer]

log_level = 2
warn_on_root = 1
