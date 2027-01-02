#!/bin/sh
# ./build.sh [folder of raylib]   (the folder that holds include/ and lib/, from github.com/raysan5/raylib/releases)
cd "$(dirname "$0")"; R=${1:-/usr/local}
case "$(uname -s)" in Darwin) L="-framework IOKit -framework Cocoa -framework OpenGL";; MINGW*|MSYS*) L="-lopengl32 -lgdi32 -lwinmm";; *) L="-lGL -lm -lpthread -ldl -lrt -lX11";; esac
cc main.c -o fair -O2 -I"$R/include" "$R/lib/libraylib.a" $L && echo "built: ./fair"
