package in.csirlab.physics;

import android.content.Context;
import android.content.SharedPreferences;
import android.webkit.JavascriptInterface;

public class LabBridge {
    static final String PREFS = "lab_widget";
    private final Context ctx;

    LabBridge(Context ctx) {
        this.ctx = ctx.getApplicationContext();
    }

    @JavascriptInterface
    public void updateWidget(String hours, String tasks, String line) {
        SharedPreferences p = ctx.getSharedPreferences(PREFS, Context.MODE_PRIVATE);
        p.edit()
                .putString("hours", hours == null ? "" : hours)
                .putString("tasks", tasks == null ? "" : tasks)
                .putString("line", line == null ? "" : line)
                .putLong("at", System.currentTimeMillis())
                .apply();
        LabWidget.refreshAll(ctx);
    }
}
