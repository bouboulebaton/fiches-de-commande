package fr.fiches.commande;
import android.app.Activity;
import android.content.Intent;
import android.content.SharedPreferences;
import android.net.Uri;
import android.os.Bundle;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.widget.Toast;
public class MainActivity extends Activity implements Runnable {
  static final String HOST = "bouboulebaton.github.io";
  static final String ONLINE = "https://bouboulebaton.github.io/fiches-de-commande/";
  static final String LOCAL = "file:///android_asset/index.html";
  private WebView w;
  private SharedPreferences p;
  volatile Uri savedUri;
  volatile String savedMime = "application/pdf";
  volatile String toast;
  private volatile String go;
  @Override protected void onCreate(Bundle b) {
    super.onCreate(b);
    p = getSharedPreferences("app", MODE_PRIVATE);
    w = new WebView(this);
    WebSettings s = w.getSettings();
    s.setJavaScriptEnabled(true);
    s.setDomStorageEnabled(true);
    s.setCacheMode(WebSettings.LOAD_DEFAULT);
    w.addJavascriptInterface(new Bridge(this), "Android");
    w.setWebViewClient(new Client(this));
    setContentView(w);
    if (b != null) w.restoreState(b);
    else if (!p.getBoolean("migrated", false)) w.loadUrl("file:///android_asset/migrate.html");
    else w.loadUrl(ONLINE);
  }
  void onMigrate(String json) {
    p.edit().putString("pending", json).putBoolean("migrated", true).apply();
    go = ONLINE; runOnUiThread(this);
  }
  void pageFinished(String url) {
    if (url == null || !url.startsWith("https://")) return;
    String j = p.getString("pending", null);
    if (j == null) return;
    String js = "Android.injected(String((function(d){var c=0;for(var k in d){if(localStorage.getItem(k)===null){localStorage.setItem(k,d[k]);c++}}return c})(" + j + ")))";
    w.evaluateJavascript(js, null);
  }
  void injected(String r) {
    p.edit().remove("pending").apply();
    if (r != null && !"0".equals(r)) { go = "reload"; runOnUiThread(this); }
  }
  public void run() {
    if (go != null) { String g = go; go = null; if ("reload".equals(g)) w.reload(); else w.loadUrl(g); return; }
    Toast.makeText(this, toast, Toast.LENGTH_LONG).show();
    Uri u = savedUri; savedUri = null;
    if (u != null) {
      try {
        Intent i = new Intent(Intent.ACTION_VIEW);
        i.setDataAndType(u, savedMime);
        i.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
        startActivity(i);
      } catch (Exception e) { }
    }
  }
  @Override protected void onSaveInstanceState(Bundle o) { super.onSaveInstanceState(o); w.saveState(o); }
  @Override public void onBackPressed() { if (w.canGoBack()) w.goBack(); else super.onBackPressed(); }
}
