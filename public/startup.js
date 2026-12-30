// Classic script, before the module graph. Must work even if the browser
// cannot parse the game. Use Capacitor's existing origin-scoped transport.
(function () {
  "use strict";
  var bridge = window.Capacitor;
  if (
    !bridge ||
    !bridge.getPlatform ||
    bridge.getPlatform() !== "android" ||
    typeof bridge.nativePromise !== "function"
  )
    return;

  function send(stage, detail, launch) {
    try {
      bridge
        .nativePromise("SeedsStartup", "mark", {
          stage: stage,
          detail: detail || "",
          launch: launch,
        })
        .catch(function () {});
    } catch (_) {
      /* No dependency on telemetry or a working bridge. */
    }
  }

  function failure(error, fallback) {
    var reason;
    switch (error && error.name) {
      case "SyntaxError":
        reason = "syntax";
        break;
      case "TypeError":
        reason = "type";
        break;
      case "ReferenceError":
        reason = "reference";
        break;
      case "SecurityError":
        reason = "security";
        break;
      case "QuotaExceededError":
        reason = "quota";
        break;
      case "RangeError":
        reason = "range";
        break;
      default:
        reason = fallback;
    }
    // Only a position in our emitted entry chunk, never the actual stack.
    try {
      var match = /\/assets\/index-[\w-]+\.js:(\d{1,7}:\d{1,7})/.exec(
        error.stack,
      );
      if (match) reason += "@" + match[1];
    } catch (_) {}
    send("error", reason);
  }
  function onError(event) {
    if (event.target === window) failure(event.error, "exception");
    else if (event.target && event.target.tagName === "SCRIPT")
      send("error", "script_load");
  }
  function onRejection(event) {
    failure(event.reason, "rejection");
  }
  window.addEventListener("error", onError, true);
  window.addEventListener("unhandledrejection", onRejection);
  window.seedsStartup = {
    mark: send,
    finish: function () {
      window.removeEventListener("error", onError, true);
      window.removeEventListener("unhandledrejection", onRejection);
    },
  };
  var api = "limited";
  try {
    if (typeof crypto.randomUUID === "function") api = "native";
    else if (typeof crypto.getRandomValues === "function")
      api = "random_values";
  } catch (_) {}
  send("js", api);
})();
