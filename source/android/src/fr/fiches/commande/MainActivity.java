package fr.fiches.commande;
import android.app.Activity;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;
public class MainActivity extends Activity implements Runnable {
  private WebView w;
  volatile Uri savedUri;
  volatile String toast;
  @Override protected void onCreate(Bundle b) {
    super.onCreate(b);
    w = new WebView(this);
    WebSettings s = w.getSettings();
    s.setJavaScriptEnabled(true);
    s.setDomStorageEnabled(true);
    w.addJavascriptInterface(new Bridge(this), "Android");
    w.setWebViewClient(new WebViewClient());
    setContentView(w);
    if (b != null) w.restoreState(b); else w.loadUrl("file:///android_asset/index.html");
  }
  public void run() {
    Toast.makeText(this, toast, Toast.LENGTH_LONG).show();
    Uri u = savedUri; savedUri = null;
    if (u != null) {
      try {
        Intent i = new Intent(Intent.ACTION_VIEW);
        i.setDataAndType(u, "application/pdf");
        i.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
        startActivity(i);
      } catch (Exception e) { }
    }
  }
  @Override protected void onSaveInstanceState(Bundle o) { super.onSaveInstanceState(o); w.saveState(o); }
  @Override public void onBackPressed() { if (w.canGoBack()) w.goBack(); else super.onBackPressed(); }
}
