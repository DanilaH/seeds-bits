// The Vite target transforms syntax, but does not supply newer built-ins.
// Keep the same semantics in workers and the UI without changing prototypes.
export const hasOwn = (object: object, key: PropertyKey) =>
  Object.prototype.hasOwnProperty.call(object, key);

export function lastItem<T>(items: readonly T[]): T | undefined {
  return items[items.length - 1];
}

export function replaceChildren(element: Element, ...nodes: Node[]) {
  if (element.replaceChildren) element.replaceChildren(...nodes);
  else {
    element.textContent = "";
    element.append(...nodes);
  }
}

// Animation.finished can reject on cancellation and is absent in early
// WebViews. As with allSettled, cleanup must run in either case.
export function settleAnimations(animations: readonly Animation[]) {
  const finished = animations.map((animation) => animation.finished);
  if (typeof Promise.allSettled === "function")
    return Promise.allSettled(finished);
  return Promise.all(
    finished.map((effect) => Promise.resolve(effect).catch(() => undefined)),
  );
}
