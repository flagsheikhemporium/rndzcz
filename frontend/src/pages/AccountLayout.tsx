// 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import { Outlet } from "react-router-dom";

import { TerminalShell } from "../components/layout/TerminalShell";

export function AccountLayout() {
  return (
    <TerminalShell
      hideTickerLoader
      statusBarTickerOverride="ACCOUNT"
      contentClassName="pb-16 md:pb-0"
      showInstallPrompt
      showMobileBottomNav
      workspacePresetStorageKey="ot:shell:account:preset"
    >
      <Outlet />
    </TerminalShell>
  );
}
