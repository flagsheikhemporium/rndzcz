// 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
const KEY = "ot:paper:selected-portfolio:v1";
export function readPaperScope(): string {
  try { return localStorage.getItem(KEY) || ""; } catch { return ""; }
}
export function writePaperScope(value: string) {
  try { localStorage.setItem(KEY, value); } catch { /* Browser persistence is optional. */ }
}
