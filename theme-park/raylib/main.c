// The World Fair in raylib: reads assets/park.tsv (what exists) and assets/demo.tsv (what stands where), and brings it to life.
// Drag or arrow keys: move. Wheel: zoom. Click a ride: who is it. Tab: day and night. Space: stop the guests.
// For pictures without hands: ./fair --shot out.png X Y ZOOM SECONDS [night]
#include "raylib.h"
#include "raymath.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define TILE 32
typedef struct { char kind[12], id[24], name[40], place[40]; Texture2D tex; int w, h, cols, frames, fps, fx, fy; } Thing;
typedef struct { int thing; float x, y, phase; } Put;
typedef struct { int thing; float x, y, tx, ty, speed, cheer, step; int dir, mood; } Guest;
typedef struct { float x, y, age; int amount; } Coin;
static Thing T[400]; static int nT; static Put P[2400]; static int nP; static Guest G[700]; static int nG; static Coin C[200];
static char map[260][200]; static int mw, mh; static float streets[32][3], aves[8][3], gateX, gateY, roadY[2]; static int nS, nA, rides, money = 5000, visitors;
static Texture2D ways[26], grass, water; static bool hasWay[26];
static int find(const char *k, const char *id) { for (int i = 0; i < nT; i++) if (!strcmp(T[i].kind, k) && !strcmp(T[i].id, id)) return i; return -1; }
static Texture2D tex(const char *dir, const char *f) { Texture2D t = LoadTexture(TextFormat("%s/%s", dir, f)); SetTextureFilter(t, TEXTURE_FILTER_POINT); return t; }
static void load(const char *dir) {
    char line[1024]; FILE *f = fopen(TextFormat("%s/park.tsv", dir), "r"); if (!f) { printf("no park.tsv in %s\n", dir); exit(1); }
    while (fgets(line, sizeof line, f)) {
        if (line[0] == '#') continue;
        Thing *t = &T[nT]; char file[64]; int a, b;
        if (sscanf(line, "%11[^\t]\t%23[^\t]\t%63[^\t]\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%39[^\t]\t%39[^\n]", t->kind, t->id, file, &t->w, &t->h, &t->cols, &t->frames, &t->fps, &t->fx, &t->fy, &a, &b, t->name, t->place) < 13) continue;
        t->tex = tex(dir, file); nT++; }
    fclose(f);
    const char *W[] = { "cobble", "slabs", "brick", "deck", "mosaic", "wave", "candy", "petal", "glow", "rubber", "crazy", "lava", "sand", "asphalt", "snow" };
    for (int i = 0; i < 15; i++) { ways[i] = tex(dir, TextFormat("ground/%s.png", W[i])); hasWay[i] = true; }
    grass = tex(dir, "ground/grass.png"); water = tex(dir, "ground/water.png");
    f = fopen(TextFormat("%s/demo.tsv", dir), "r"); if (!f) { printf("no demo.tsv\n"); exit(1); } int row = 0;
    while (fgets(line, sizeof line, f)) {
        char k[12], id[24]; float a, b, c;
        if (sscanf(line, "map\t%d\t%d", &mw, &mh) == 2) continue;
        if (!strncmp(line, "row\t", 4)) { memcpy(map[row++], line + 4, mw); continue; }
        if (sscanf(line, "street\t%f\t%f\t%f", &a, &b, &c) == 3) { streets[nS][0] = a; streets[nS][1] = b; streets[nS++][2] = c; }
        else if (sscanf(line, "avenue\t%f\t%f\t%f", &a, &b, &c) == 3) { aves[nA][0] = a; aves[nA][1] = b; aves[nA++][2] = c; }
        else if (sscanf(line, "gate\t%f\t%f", &a, &b) == 2) { gateX = a; gateY = b; }
        else if (sscanf(line, "road\t%f\t%f", &a, &b) == 2) { roadY[0] = a; roadY[1] = b; }
        else if (sscanf(line, "put\t%11s\t%23s\t%f\t%f", k, id, &a, &b) == 4) { int t = find(k, id); if (t >= 0) { P[nP].thing = t; P[nP].x = a; P[nP].y = b; P[nP++].phase = GetRandomValue(0, 99) / 10.f; rides += !strcmp(k, "ride"); } } }
    fclose(f); }
static char at(int x, int y) { return x < 0 || y < 0 || x >= mw || y >= mh ? '.' : map[y][x]; }
static void ground(Rectangle v, float t) {
    int x0 = fmaxf(0, v.x / TILE), y0 = fmaxf(0, v.y / TILE), x1 = fminf(mw - 1, (v.x + v.width) / TILE), y1 = fminf(mh - 1, (v.y + v.height) / TILE);
    for (int y = y0; y <= y1; y++) for (int x = x0; x <= x1; x++) {
        int g = (x * 7 + y * 13 + x * y) % 11; g = g > 4 ? 0 : g; DrawTextureRec(grass, (Rectangle){ g * TILE, 0, TILE, TILE }, (Vector2){ x * TILE, y * TILE }, WHITE); char c = at(x, y);
        if (c >= 'a') { int b = (at(x, y - 1) != '.') | (at(x + 1, y) != '.') << 1 | (at(x, y + 1) != '.') << 2 | (at(x - 1, y) != '.') << 3; DrawTextureRec(ways[c - 'a'], (Rectangle){ b * TILE, 0, TILE, TILE }, (Vector2){ x * TILE, y * TILE }, WHITE); } } }
static void frame(const Thing *t, int f, float x, float y, Color c) { DrawTextureRec(t->tex, (Rectangle){ (f % t->cols) * t->w, (f / t->cols) * t->h, t->w, t->h }, (Vector2){ roundf(x - t->fx), roundf(y - t->fy) }, c); }
static void shadow(float x, float y, float w) { Color c = { 20, 50, 40, 60 }; int n = w / 5; for (int k = -n; k <= n; k += 1) { float q = w / 2 * sqrtf(1 - (float)(k * k) / ((n + 1) * (n + 1))); DrawRectangle(x - q, y + k, 2 * q, 1, c); } }
static void aim(Guest *g) {  // where to next: along the street, or at a crossing into another one
    float best = 1e9; int s = 0; for (int i = 0; i < nS; i++) if (fabsf(streets[i][0] - g->y) < best) { best = fabsf(streets[i][0] - g->y); s = i; }
    for (int i = 0; i < nA; i++) if (fabsf(aves[i][0] - g->x) < 20 && GetRandomValue(0, 9) < 6) { int n = Clamp(s + (GetRandomValue(0, 1) ? 1 : -1), 0, nS - 1); g->tx = aves[i][0] + GetRandomValue(-34, 34); g->ty = streets[n][0] + GetRandomValue(-30, 34); return; }
    if (GetRandomValue(0, 9) < 3) { g->tx = aves[GetRandomValue(0, nA - 1)][0]; g->ty = g->y; } else { g->tx = Clamp(g->x + GetRandomValue(-420, 420), streets[s][1], streets[s][2]); g->ty = streets[s][0] + GetRandomValue(-32, 36); } }
static void step(Guest *g, float dt) {
    if (g->cheer > 0) { g->cheer -= dt; return; }
    float dx = g->tx - g->x, dy = g->ty - g->y, d = sqrtf(dx * dx + dy * dy);
    if (d < 3) { if (GetRandomValue(0, 9) < 2) g->cheer = 1.6f; if (GetRandomValue(0, 9) < 3) for (int i = 0; i < 200; i++) if (C[i].age <= 0) { C[i] = (Coin){ g->x, g->y - 40, 1.2f, GetRandomValue(2, 9) }; money += C[i].amount; break; } aim(g); return; }
    float v = g->speed * dt; g->x += dx / d * v; g->y += dy / d * v; g->step += v / 7; g->dir = fabsf(dx) > fabsf(dy) ? (dx < 0 ? 1 : 2) : (dy < 0 ? 3 : 0); }
typedef struct { float y; int type, i; } Ord; static Ord O[3600]; static int cmp(const void *a, const void *b) { float d = ((Ord *)a)->y - ((Ord *)b)->y; return (d > 0) - (d < 0); }
int main(int n, char **v) {
    bool shot = n > 6 && !strcmp(v[1], "--shot"), night = n > 7; SetTraceLogLevel(LOG_WARNING); SetConfigFlags(FLAG_WINDOW_RESIZABLE | FLAG_VSYNC_HINT); InitWindow(1280, 800, "World Fair"); SetTargetFPS(60);
    const char *dir = DirectoryExists("assets") ? "assets" : DirectoryExists("../assets") ? "../assets" : TextFormat("%s../assets", GetApplicationDirectory()); static char keep[512]; strncpy(keep, dir, 511); load(keep);
    int folk[64], nf = 0; for (int i = 0; i < nT; i++) if (!strcmp(T[i].kind, "guest") || !strcmp(T[i].kind, "staff") || (!strcmp(T[i].kind, "mascot"))) folk[nf++] = i;
    for (nG = 0; nG < 620; nG++) { int s = GetRandomValue(0, nS - 1); Guest *g = &G[nG]; g->thing = folk[GetRandomValue(0, nG % 12 == 0 ? nf - 1 : 31)]; g->x = GetRandomValue(streets[s][1], streets[s][2]); g->y = streets[s][0] + GetRandomValue(-32, 36); g->speed = GetRandomValue(26, 52); aim(g); } visitors = nG;
    Camera2D cam = { 0 }; cam.zoom = 1; cam.target = (Vector2){ gateX, gateY - 260 }; cam.offset = (Vector2){ 640, 400 }; if (shot) { cam.target = (Vector2){ atof(v[3]), atof(v[4]) }; cam.zoom = atof(v[5]); } float t = 0, until = shot ? atof(v[6]) : 1e9; bool stop = false; int chosen = -1; Vector2 down = { 0 };
    while (!WindowShouldClose()) {
        float dt = shot ? 1 / 30.f : fminf(GetFrameTime(), .05f); t += dt; cam.offset = (Vector2){ GetScreenWidth() / 2, GetScreenHeight() / 2 }; float k = 700 * dt / cam.zoom;
        if (IsKeyDown(KEY_RIGHT) || IsKeyDown(KEY_D)) cam.target.x += k; if (IsKeyDown(KEY_LEFT) || IsKeyDown(KEY_A)) cam.target.x -= k; if (IsKeyDown(KEY_DOWN) || IsKeyDown(KEY_S)) cam.target.y += k; if (IsKeyDown(KEY_UP) || IsKeyDown(KEY_W)) cam.target.y -= k;
        if (IsMouseButtonPressed(0)) down = GetMousePosition(); if (IsMouseButtonDown(0)) cam.target = Vector2Subtract(cam.target, Vector2Scale(GetMouseDelta(), 1 / cam.zoom));
        float wh = GetMouseWheelMove(); if (wh) { float z[] = { .25f, .5f, 1, 2, 3, 4 }; int i = 0; while (i < 5 && z[i] < cam.zoom - .01f) i++; i = Clamp(i + (wh > 0 ? 1 : -1), 0, 5); Vector2 m = GetScreenToWorld2D(GetMousePosition(), cam); cam.zoom = z[i]; cam.target = Vector2Add(cam.target, Vector2Subtract(m, GetScreenToWorld2D(GetMousePosition(), cam))); }
        if (IsMouseButtonReleased(0) && Vector2Distance(down, GetMousePosition()) < 5) { Vector2 m = GetScreenToWorld2D(GetMousePosition(), cam); chosen = -1; float by = -1; for (int i = 0; i < nP; i++) { Thing *q = &T[P[i].thing]; if (CheckCollisionPointRec(m, (Rectangle){ P[i].x - q->fx, P[i].y - q->fy, q->w, q->h }) && P[i].y > by && strcmp(q->kind, "deco") && strcmp(q->kind, "tree")) { chosen = i; by = P[i].y; } } }
        if (IsKeyPressed(KEY_TAB)) night = !night; if (IsKeyPressed(KEY_SPACE)) stop = !stop;
        cam.target.x = Clamp(cam.target.x, 0, mw * TILE); cam.target.y = Clamp(cam.target.y, 0, mh * TILE);
        if (!stop) for (int i = 0; i < nG; i++) step(&G[i], dt); for (int i = 0; i < 200; i++) if (C[i].age > 0) { C[i].age -= dt; C[i].y -= 18 * dt; }
        Vector2 a = GetScreenToWorld2D((Vector2){ 0 }, cam), b = GetScreenToWorld2D((Vector2){ GetScreenWidth(), GetScreenHeight() }, cam); Rectangle view = { a.x, a.y, b.x - a.x, b.y - a.y }; int no = 0;
        for (int i = 0; i < nP; i++) { Thing *q = &T[P[i].thing]; if (CheckCollisionRecs(view, (Rectangle){ P[i].x - q->fx, P[i].y - q->fy, q->w, q->h })) O[no++] = (Ord){ P[i].y, 0, i }; }
        for (int i = 0; i < nG; i++) if (CheckCollisionPointRec((Vector2){ G[i].x, G[i].y }, (Rectangle){ view.x - 40, view.y - 10, view.width + 80, view.height + 70 })) O[no++] = (Ord){ G[i].y, 1, i };
        const char *car[] = { "bus1", "bus2", "bus3", "van", "truck" }; for (int i = 0; i < 5; i++) O[no++] = (Ord){ roadY[i % 2], 2, i }; qsort(O, no, sizeof(Ord), cmp);
        BeginDrawing(); ClearBackground((Color){ 44, 96, 196, 255 }); BeginMode2D(cam); ground(view, t);
        for (int i = 0; i < no; i++) {
            if (O[i].type == 0) { Put *p = &P[O[i].i]; Thing *q = &T[p->thing]; bool ride = !strcmp(q->kind, "ride"); if (!ride && strcmp(q->kind, "deco") == 0) shadow(p->x + 3, p->y, fminf(q->w * .7f, 60)); if (!strcmp(q->kind, "tree")) shadow(p->x + 4, p->y, q->w * .6f); frame(q, (int)((t + p->phase) * q->fps) % q->frames, p->x, p->y, WHITE); }
            if (O[i].type == 1) { Guest *g = &G[O[i].i]; Thing *q = &T[g->thing]; int f = g->cheer > 0 ? ((int)(g->cheer * 6) % 2 ? 5 : 4) : (int)g->step % 4; shadow(g->x, g->y, 13); frame(q, (g->cheer > 0 ? 0 : g->dir) * 6 + f, g->x, g->y, WHITE); }
            if (O[i].type == 2) { int c = find("car", car[O[i].i]); float L = mw * TILE + 500, x = fmodf(t * (70 + 14 * O[i].i) + O[i].i * 900, L) - 250; Thing *q = &T[c]; int f = (int)(t * 8) % q->frames; if (O[i].i % 2) { Rectangle r = { (f % q->cols) * q->w, (f / q->cols) * q->h, -q->w, q->h }; DrawTextureRec(q->tex, r, (Vector2){ roundf(L - 250 - x - q->fx), roadY[1] - q->fy }, WHITE); } else frame(q, f, x, roadY[0], WHITE); } }
        for (int i = 0; i < 200; i++) if (C[i].age > 0) DrawText(TextFormat("+$%d", C[i].amount), C[i].x - 10, C[i].y, 10, (Color){ 255, 236, 120, 255 });
        if (night) { DrawRectangleRec(view, (Color){ 16, 12, 62, 158 }); BeginBlendMode(BLEND_ADDITIVE); for (int i = 0; i < nP; i++) { Thing *q = &T[P[i].thing]; bool lamp = !strncmp(q->id, "lamp", 4), big = !strcmp(q->kind, "ride") || !strcmp(q->kind, "shop") || !strcmp(q->kind, "game") || !strcmp(q->kind, "house"); if (!lamp && !big) continue; Vector2 c = { P[i].x, P[i].y - q->h * (lamp ? .75f : .45f) }; if (!CheckCollisionCircleRec(c, 180, view)) continue; float R = lamp ? 86 : fminf(q->w, q->h) * .8f; for (int r = 12; r > 0; r--) DrawCircleV(c, R * r / 12, (Color){ 120, 84, 38, lamp ? 24 : 17 }); } EndBlendMode(); }
        EndMode2D();
        DrawRectangle(12, 12, 330, 54, (Color){ 36, 44, 52, 225 }); DrawText(TextFormat("$ %d", money), 26, 20, 20, (Color){ 253, 238, 156, 255 }); DrawText(TextFormat("%d guests   %d rides", visitors, rides), 26, 44, 10, RAYWHITE); if (!shot) DrawFPS(GetScreenWidth() - 90, 14);
        if (chosen >= 0) { Thing *q = &T[P[chosen].thing]; int w = fmaxf(240, MeasureText(q->name, 30) + 40); DrawRectangle(12, GetScreenHeight() - 92, w, 80, (Color){ 36, 44, 52, 235 }); DrawText(q->name, 28, GetScreenHeight() - 80, 30, (Color){ 255, 246, 224, 255 }); DrawText(q->place, 28, GetScreenHeight() - 42, 20, (Color){ 140, 200, 56, 255 }); }
        EndDrawing(); if (t >= until) { Image im = LoadImageFromScreen(); ExportImage(im, v[2]); break; } }
    CloseWindow(); return 0; }
