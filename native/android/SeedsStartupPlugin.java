package com.seedsbits.game.preview;

import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;

@CapacitorPlugin(name = "SeedsStartup")
public class SeedsStartupPlugin extends Plugin {
  @PluginMethod public void mark(PluginCall call) {
    MainActivity activity = (MainActivity) getActivity();
    String stage = call.getString("stage"), detail = call.getString("detail", "");
    String launch = call.getString("launch");
    activity.runOnUiThread(() -> activity.startup.mark(stage, detail, launch));
    call.resolve();
  }
}
