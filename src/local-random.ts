// Offline game IDs and shuffle seeds only. Never use these for secrets or
// proof of a reward. Some Android WebViews expose only getRandomValues.
let sequence = 0;

export function localId(): string {
  try {
    if (typeof crypto.randomUUID === "function") return crypto.randomUUID();
  } catch {
    // A missing or restricted Crypto object must not abort module loading.
  }

  const bytes = new Uint8Array(16);
  try {
    crypto.getRandomValues(bytes);
  } catch {
    // Keep IDs distinct within a launch even if the fallback RNG repeats.
    for (let i = 0; i < 12; i++) bytes[i] = Math.random() * 256;
    new DataView(bytes.buffer).setUint32(12, ++sequence);
  }
  bytes[6] = (bytes[6] & 0x0f) | 0x40;
  bytes[8] = (bytes[8] & 0x3f) | 0x80;
  const hex = Array.from(bytes, (b) => b.toString(16).padStart(2, "0")).join(
    "",
  );
  return [
    hex.slice(0, 8),
    hex.slice(8, 12),
    hex.slice(12, 16),
    hex.slice(16, 20),
    hex.slice(20),
  ].join("-");
}

export function randomSeed(): number {
  try {
    return crypto.getRandomValues(new Uint32Array(1))[0];
  } catch {
    return Math.floor(Math.random() * 0x100000000);
  }
}
