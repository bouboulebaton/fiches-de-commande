package fr.fiches.commande;
import android.content.Intent;
import android.net.Uri;
import android.webkit.WebResourceError;
import android.webkit.WebResourceRequest;
import android.webkit.WebView;
import android.webkit.WebViewClient;
public class Client extends WebViewClient {
  private final MainActivity a;
  public Client(MainActivity a) { this.a = a; }
  @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
    Uri u = r.getUrl();
    if ("file".equals(u.getScheme()) || MainActivity.HOST.equals(u.getHost())) return false;
    try { a.startActivity(new Intent(Intent.ACTION_VIEW, u)); } catch (Exception e) { }
    return true;
  }
  @Override public void onReceivedError(WebView v, WebResourceRequest r, WebResourceError e) {
    if (r.isForMainFrame() && "https".equals(r.getUrl().getScheme())) v.loadUrl(MainActivity.LOCAL);
  }
  @Override public void onPageFinished(WebView v, String url) { a.pageFinished(url); }
}
