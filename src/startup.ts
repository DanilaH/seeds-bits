// No telemetry transport on web. The Android bootstrap is a separate classic
// script, so a broken module graph can still report to the Activity.
type Phase =
  | "modules"
  | "storage"
  | "settings"
  | "content"
  | "platform"
  | "save"
  | "services"
  | "route"
  | "render";
type EntryState = "normal" | "save_failed" | "protected" | "warning";

declare global {
  interface Window {
    seedsStartup?: {
      mark(stage: string, detail?: string, launch?: string): void;
      finish(): void;
    };
  }
}

export function bootPhase(phase: Phase, launch?: string) {
  window.seedsStartup?.mark("phase", phase, launch);
}

let ready = false;
let boardReady = false;
let frame = 0;
let entryState: EntryState = "normal";

function visible(element: Element | null) {
  if (!element) return false;
  const rect = element.getBoundingClientRect();
  const style = getComputedStyle(element);
  return (
    rect.width > 0 &&
    rect.height > 0 &&
    rect.top < innerHeight &&
    rect.left < innerWidth &&
    rect.bottom > 0 &&
    rect.right > 0 &&
    style.visibility === "visible" &&
    style.opacity !== "0"
  );
}

// Called after boot and when leaving the menu. A restored background board
// behind a dialog is not an entry to play. Wait for a real layout and paint.
export function observeEntry(state?: EntryState) {
  const monitor = window.seedsStartup;
  if (!monitor || boardReady) return;
  if (state) entryState = state;
  cancelAnimationFrame(frame);
  let retries = 0;
  function inspect() {
    if (boardReady) return;
    const app = document.getElementById("app");
    const dialog = document.querySelector("dialog[open]");
    const screen = dialog
      ? visible(dialog)
        ? "home"
        : null
      : visible(document.getElementById("win"))
        ? "result"
        : visible(document.getElementById("board")) &&
            document.querySelector("#board button[data-index]:not([disabled])")
          ? visible(document.getElementById("lesson"))
            ? "lesson"
            : "board"
          : null;
    if (
      document.hidden ||
      !app ||
      app.inert ||
      app.classList.contains("locale-pending") ||
      !screen
    ) {
      if (retries++ < 60) frame = requestAnimationFrame(inspect);
      return;
    }
    if (!ready) {
      ready = true;
      monitor!.mark("ready", screen + "_" + entryState);
      monitor!.finish();
    }
    if (screen === "board" || screen === "lesson") {
      boardReady = true;
      monitor!.mark("board");
      const board = document.getElementById("board")!;
      function tapped(event: Event) {
        if (
          !event.isTrusted ||
          !(event.target instanceof Element) ||
          !event.target.closest("button[data-index]")
        )
          return;
        board.removeEventListener("pointerdown", tapped, true);
        monitor!.mark("tap");
      }
      board.addEventListener("pointerdown", tapped, true);
    }
  }
  frame = requestAnimationFrame(() => {
    frame = requestAnimationFrame(inspect);
  });
}
