// 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import { describe, expect, it } from "vitest";

import { CommoditiesPage } from "../pages/Commodities";

describe("CommoditiesPage", () => {
  it("exports the commodities terminal page", () => {
    expect(CommoditiesPage).toBeTypeOf("function");
  });
});
