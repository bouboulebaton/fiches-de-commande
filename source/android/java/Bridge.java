package fr.fiches.commande;
import android.content.ContentValues;
import android.net.Uri;
import android.os.Environment;
import android.provider.MediaStore;
import android.util.Base64;
import android.webkit.JavascriptInterface;
import java.io.OutputStream;
public class Bridge {
  private final MainActivity a;
  public Bridge(MainActivity a) { this.a = a; }
  @JavascriptInterface public void savePdf(String b64, String name) { saveFile(b64, name, "application/pdf"); }
  @JavascriptInterface public void saveFile(String b64, String name, String mime) {
    try {
      byte[] data = Base64.decode(b64, Base64.DEFAULT);
      ContentValues v = new ContentValues();
      v.put(MediaStore.MediaColumns.DISPLAY_NAME, name);
      v.put(MediaStore.MediaColumns.MIME_TYPE, mime);
      v.put(MediaStore.MediaColumns.RELATIVE_PATH, Environment.DIRECTORY_DOWNLOADS);
      Uri uri = a.getContentResolver().insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, v);
      OutputStream os = a.getContentResolver().openOutputStream(uri);
      os.write(data); os.close();
      a.savedUri = uri; a.savedMime = mime; a.toast = "Fichier enregistré dans Téléchargements";
    } catch (Exception e) {
      a.savedUri = null; a.toast = "Échec de l'export";
    }
    a.runOnUiThread(a);
  }
  @JavascriptInterface public void migrate(String json) { a.onMigrate(json); }
  @JavascriptInterface public void injected(String c) { a.injected(c); }
  @JavascriptInterface public boolean isApp() { return true; }
}
