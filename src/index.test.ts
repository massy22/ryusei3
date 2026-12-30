import { describe, expect, it } from "vitest";
import { handleRequest, resolveLegacyRedirect } from "./index";

describe("chipcom-ryusei3 legacy query redirects", () => {
  it("returns 410 Gone for MenuBar.html and InterWikiName.html", () => {
    expect(resolveLegacyRedirect(new URL("https://chipcom.org/ryusei3/?MenuBar.html"))?.status).toBe(410);
    expect(resolveLegacyRedirect(new URL("https://chipcom.org/ryusei3/?InterWikiName.html"))?.status).toBe(410);
  });

  it("redirects FAQ query to /ryusei3/docs/FAQ-よくある質問/", () => {
    const res = resolveLegacyRedirect(
      new URL("https://chipcom.org/ryusei3/?FAQ%EF%BD%9E%E3%82%88%E3%81%8F%E3%81%82%E3%82%8B%E8%B3%AA%E5%95%8F.html")
    );
    expect(res?.status).toBe(301);
    expect(res?.headers.get("Location")).toBe(encodeURI("https://chipcom.org/ryusei3/docs/FAQ-よくある質問/"));
  });

  it.each([
    [
      "第3話〜クラブ・ストロング戦.html",
      "https://chipcom.org/ryusei3/?%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AA%E3%83%BC%E6%94%BB%E7%95%A5/%E7%AC%AC3%E8%A9%B1%EF%BD%9E%E3%82%AF%E3%83%A9%E3%83%96%E3%83%BB%E3%82%B9%E3%83%88%E3%83%AD%E3%83%B3%E3%82%B0%E6%88%A6.html",
      "https://chipcom.org/ryusei3/docs/%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AA%E3%83%BC%E6%94%BB%E7%95%A5/%E7%AC%AC3%E8%A9%B1-%E3%82%AF%E3%83%A9%E3%83%96-%E3%82%B9%E3%83%88%E3%83%AD%E3%83%B3%E3%82%B0%E6%88%A6/",
    ],
    [
      "第4話〜クイーン・ヴァルゴ戦.html",
      "https://chipcom.org/ryusei3/?%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AA%E3%83%BC%E6%94%BB%E7%95%A5/%E7%AC%AC4%E8%A9%B1%EF%BD%9E%E3%82%AF%E3%82%A4%E3%83%BC%E3%83%B3%E3%83%BB%E3%83%B4%E3%82%A1%E3%83%AB%E3%82%B4%E6%88%A6.html",
      "https://chipcom.org/ryusei3/docs/%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AA%E3%83%BC%E6%94%BB%E7%95%A5/%E7%AC%AC4%E8%A9%B1-%E3%82%AF%E3%82%A4%E3%83%BC%E3%83%B3-%E3%83%B4%E3%82%A1%E3%83%AB%E3%82%B4%E6%88%A6/",
    ],
    [
      "第6話〜グレイブ・ジョーカー戦.html",
      "https://chipcom.org/ryusei3/?%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AA%E3%83%BC%E6%94%BB%E7%95%A5/%E7%AC%AC6%E8%A9%B1%EF%BD%9E%E3%82%B0%E3%83%AC%E3%82%A4%E3%83%96%E3%83%BB%E3%82%B8%E3%83%A7%E3%83%BC%E3%82%AB%E3%83%BC%E6%88%A6.html",
      "https://chipcom.org/ryusei3/docs/%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AA%E3%83%BC%E6%94%BB%E7%95%A5/%E7%AC%AC6%E8%A9%B1-%E3%82%B0%E3%83%AC%E3%82%A4%E3%83%96-%E3%82%B8%E3%83%A7%E3%83%BC%E3%82%AB%E3%83%BC%E6%88%A6/",
    ],
  ])("redirects story page %s", (_name, input, expected) => {
    const res = resolveLegacyRedirect(new URL(input));
    expect(res?.status).toBe(301);
    expect(res?.headers.get("Location")).toBe(expected);
  });

  it("redirects generic *.html query to /ryusei3/docs/<name>/", () => {
    const res = resolveLegacyRedirect(
      new URL("https://chipcom.org/ryusei3/?%E3%82%B5%E3%83%86%E3%83%A9%E3%82%A4%E3%83%88%E3%82%B5%E3%83%BC%E3%83%90%E3%83%BC.html")
    );
    expect(res?.status).toBe(301);
    expect(res?.headers.get("Location")).toBe(
      "https://chipcom.org/ryusei3/docs/%E3%82%B5%E3%83%86%E3%83%A9%E3%82%A4%E3%83%88%E3%82%B5%E3%83%BC%E3%83%90%E3%83%BC/"
    );
  });

  it("passes non-matching requests to ASSETS", async () => {
    const mockAssets = {
      fetch: async () => new Response("OK", { status: 200 }),
    };

    const res = await handleRequest(new Request("https://chipcom.org/ryusei3/"), mockAssets);
    expect(res.status).toBe(200);
  });
});
