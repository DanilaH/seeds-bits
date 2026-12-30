import { OwnedDomMotion as KitMotion } from "./vendor/mini-games-kit/owned-dom-motion";

// Older WebViews can animate but cannot confirm the replacement semantics
// required by the kit. Keep the final DOM state and skip this decoration.
export class OwnedDomMotion extends KitMotion {
  override animate(...args: Parameters<KitMotion["animate"]>) {
    if (
      typeof KeyframeEffect === "undefined" ||
      !("composite" in KeyframeEffect.prototype) ||
      !KeyframeEffect.prototype.getKeyframes ||
      !Element.prototype.getAnimations
    )
      return null;
    return super.animate(...args);
  }
}
