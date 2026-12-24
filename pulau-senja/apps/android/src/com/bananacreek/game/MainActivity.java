package com.bananacreek.game;

import android.app.Activity;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.Context;
import android.content.Intent;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.view.DisplayCutout;
import android.view.View;
import android.view.WindowInsets;
import android.view.WindowManager;
import android.webkit.JavascriptInterface;
import android.webkit.RenderProcessGoneDetail;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;
import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.nio.charset.StandardCharsets;

/** Banana Creek for Android: the whole screen is one offline page. Farms are plain files in the app's own folder. */
public class MainActivity extends Activity {
    private static final int OPEN = 1, SAVE = 2;
    private WebView web;
    private ValueCallback<Uri[]> picked;
    private String copyText;
    private volatile String insets = "0,0,0,0";

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        if (Build.VERSION.SDK_INT >= 28) {
            WindowManager.LayoutParams p = getWindow().getAttributes();
            p.layoutInDisplayCutoutMode = WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES;
            getWindow().setAttributes(p);
        }
        show();
    }

    private void show() {
        web = new WebView(this);
        web.setBackgroundColor(0xFF2A1C20);
        web.setOverScrollMode(View.OVER_SCROLL_NEVER);
        web.setVerticalScrollBarEnabled(false);
        web.setHorizontalScrollBarEnabled(false);
        web.setHapticFeedbackEnabled(false);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setTextZoom(100);
        s.setUseWideViewPort(true);
        s.setLoadWithOverviewMode(true);
        s.setSupportZoom(false);
        s.setAllowContentAccess(true);
        s.setAllowFileAccess(false);
        web.addJavascriptInterface(new Bridge(), "BananaApp");
        web.setWebViewClient(new WebViewClient() {
            @Override
            public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
                return true; // the game never leaves its own page
            }

            @Override
            public boolean onRenderProcessGone(WebView v, RenderProcessGoneDetail d) {
                v.destroy(); // the phone took the memory back while the game was away: start the page again, the farm is in its file
                show();
                return true;
            }
        });
        web.setWebChromeClient(new WebChromeClient() {
            @Override
            public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> cb, FileChooserParams p) {
                if (picked != null) picked.onReceiveValue(null);
                picked = cb;
                Intent i = new Intent(Intent.ACTION_OPEN_DOCUMENT);
                i.addCategory(Intent.CATEGORY_OPENABLE);
                i.setType("*/*");
                try {
                    startActivityForResult(i, OPEN);
                } catch (RuntimeException e) {
                    picked = null;
                    cb.onReceiveValue(null);
                    note("This phone has no app to pick a file with.");
                }
                return true;
            }
        });
        web.setOnApplyWindowInsetsListener(new View.OnApplyWindowInsetsListener() {
            @Override
            public WindowInsets onApplyWindowInsets(View v, WindowInsets w) {
                if (Build.VERSION.SDK_INT >= 28) {
                    DisplayCutout c = w.getDisplayCutout();
                    float d = getResources().getDisplayMetrics().density;
                    insets = c == null ? "0,0,0,0" : Math.round(c.getSafeInsetLeft() / d) + "," + Math.round(c.getSafeInsetTop() / d) + "," + Math.round(c.getSafeInsetRight() / d) + "," + Math.round(c.getSafeInsetBottom() / d);
                    web.evaluateJavascript("window.bananaInsets&&bananaInsets(" + insets + ")", null);
                }
                return v.onApplyWindowInsets(w);
            }
        });
        setContentView(web);
        wide();
        web.loadUrl("file:///android_asset/index.html");
    }

    /** Hides the bars at the edges; a swipe shows them for a moment. */
    private void wide() {
        getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_LAYOUT_STABLE | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
    }

    @Override
    public void onWindowFocusChanged(boolean has) {
        super.onWindowFocusChanged(has);
        if (has) wide();
    }

    @Override
    public void onBackPressed() {
        web.evaluateJavascript("window.bananaBack?bananaBack():'quit'", new ValueCallback<String>() {
            @Override
            public void onReceiveValue(String r) {
                if (r == null || !r.contains("stay")) finish();
            }
        });
    }

    @Override
    protected void onPause() {
        web.evaluateJavascript("window.bananaLeave&&bananaLeave()", null);
        web.onPause(); // the page hears that it is hidden and stops its music
        super.onPause();
    }

    @Override
    protected void onResume() {
        super.onResume();
        web.onResume();
        wide();
    }

    @Override
    protected void onDestroy() {
        web.destroy();
        super.onDestroy();
    }

    @Override
    protected void onActivityResult(int code, int result, Intent data) {
        Uri u = result == RESULT_OK && data != null ? data.getData() : null;
        if (code == OPEN && picked != null) {
            picked.onReceiveValue(u == null ? null : new Uri[] {u});
            picked = null;
        } else if (code == SAVE && u != null && copyText != null) {
            try (OutputStream o = getContentResolver().openOutputStream(u)) {
                o.write(copyText.getBytes(StandardCharsets.UTF_8));
                note("A copy of your farm is saved.");
            } catch (IOException | RuntimeException e) {
                note("The copy could not be saved there.");
            }
        }
        if (code == SAVE) copyText = null;
    }

    private void note(String t) {
        Toast.makeText(this, t, Toast.LENGTH_LONG).show();
    }

    /** What the page sees as window.BananaApp. These run on the page's own thread. */
    private class Bridge {
        private File at(String key) {
            if (key == null || !key.matches("[a-z0-9_]{1,40}")) return null;
            File d = new File(getFilesDir(), "saves");
            d.mkdirs();
            return new File(d, key + ".json");
        }

        @JavascriptInterface
        public String kind() {
            return "android";
        }

        @JavascriptInterface
        public String get(String key) {
            File f = at(key);
            if (f == null || !f.exists()) return null;
            try (InputStream in = new FileInputStream(f)) {
                ByteArrayOutputStream b = new ByteArrayOutputStream();
                byte[] part = new byte[65536];
                for (int n; (n = in.read(part)) > 0; ) b.write(part, 0, n);
                return new String(b.toByteArray(), StandardCharsets.UTF_8);
            } catch (IOException e) {
                return null;
            }
        }

        /** Written beside the old file and then put in its place, so a flat battery cannot leave half a farm. */
        @JavascriptInterface
        public synchronized boolean put(String key, String text) {
            File f = at(key);
            if (f == null || text == null) return false;
            File n = new File(f.getPath() + ".new");
            try (FileOutputStream o = new FileOutputStream(n)) {
                o.write(text.getBytes(StandardCharsets.UTF_8));
                o.getFD().sync();
            } catch (IOException e) {
                return false;
            }
            return n.renameTo(f);
        }

        @JavascriptInterface
        public void del(String key) {
            File f = at(key);
            if (f != null) f.delete();
        }

        @JavascriptInterface
        public String insets() {
            return insets;
        }

        @JavascriptInterface
        public void copy(final String text) {
            runOnUiThread(new Runnable() {
                @Override
                public void run() {
                    try {
                        ((ClipboardManager) getSystemService(Context.CLIPBOARD_SERVICE)).setPrimaryClip(ClipData.newPlainText("Banana Creek", text));
                    } catch (RuntimeException e) {
                        note("The code is too long to copy. Save a copy to a file instead.");
                    }
                }
            });
        }

        @JavascriptInterface
        public void saveFile(final String name, final String text) {
            runOnUiThread(new Runnable() {
                @Override
                public void run() {
                    copyText = text;
                    Intent i = new Intent(Intent.ACTION_CREATE_DOCUMENT);
                    i.addCategory(Intent.CATEGORY_OPENABLE);
                    i.setType("text/plain");
                    i.putExtra(Intent.EXTRA_TITLE, name);
                    try {
                        startActivityForResult(i, SAVE);
                    } catch (RuntimeException e) {
                        copyText = null;
                        note("This phone has no place to save files.");
                    }
                }
            });
        }

        @JavascriptInterface
        public void full(boolean on) {}

        @JavascriptInterface
        public void quit() {
            runOnUiThread(new Runnable() {
                @Override
                public void run() {
                    finish();
                }
            });
        }
    }
}
