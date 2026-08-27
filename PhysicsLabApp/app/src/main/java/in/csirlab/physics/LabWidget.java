package in.csirlab.physics;

import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.widget.RemoteViews;

public class LabWidget extends AppWidgetProvider {
    @Override
    public void onUpdate(Context context, AppWidgetManager mgr, int[] ids) {
        SharedPreferences p = context.getSharedPreferences(LabBridge.PREFS, Context.MODE_PRIVATE);
        String hours = p.getString("hours", "—");
        String tasks = p.getString("tasks", "");
        String line = p.getString("line", "Open the lab");
        if (line == null || line.trim().isEmpty()) line = "Open the lab";

        Intent open = new Intent(context, MainActivity.class);
        PendingIntent pi = PendingIntent.getActivity(
                context, 0, open, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);

        for (int id : ids) {
            RemoteViews rv = new RemoteViews(context.getPackageName(), R.layout.lab_widget);
            rv.setTextViewText(R.id.wTitle, "PHYSICS LAB");
            rv.setTextViewText(R.id.wHours, hours + " h");
            rv.setTextViewText(R.id.wLine, tasks.isEmpty() ? line : tasks);
            rv.setOnClickPendingIntent(R.id.wRoot, pi);
            mgr.updateAppWidget(id, rv);
        }
    }

    public static void refreshAll(Context context) {
        AppWidgetManager mgr = AppWidgetManager.getInstance(context);
        int[] ids = mgr.getAppWidgetIds(new ComponentName(context, LabWidget.class));
        if (ids != null && ids.length > 0) {
            new LabWidget().onUpdate(context, mgr, ids);
        }
    }
}
