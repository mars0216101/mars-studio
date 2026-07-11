---
name: anncheng001-wechat-format
description: >
  程安公众号排版。Use when Codex needs to generate or repair WeChat Official Account compatible HTML for hard-tech daily news drafts, especially from Markdown/OCR article text plus a source summary containing mp.weixin.qq.com links. Produces the blue-gold AnnCheng layout with title block, disclaimer, two verified native account cards for 超级转行 and 程安AnnCheng, numbered sections, editorial bolding, inline underlined links, source rows, and information index.
---

# 程安公众号排版

Use this skill to turn hard-tech news drafts into stable, copy-paste friendly WeChat Official Account HTML.

## Core Contract

- Preserve the user's article body. Do not summarize, rewrite, delete, or rearrange body paragraphs unless explicitly asked.
- Add only presentation layers: title block, recommendation lines, account card, section numbers, section subtitles, inline links, editorial bolding, source rows, and information index.
- Require source links from a summary/source file. Do not invent links. Links must be `https://mp.weixin.qq.com/s/...`.
- Generate HTML with inline CSS only. Do not use `<style>`, `<script>`, `javascript:`, external CSS, or `border-bottom`.
- Save output as `output/wechat/article_for_wechat.html`; if a dated copy exists or is expected, also save `output/wechat/article_for_wechat_YYYY-MM-DD.html` and keep both identical.
- Include `<meta charset="UTF-8">` as the first line for local preview.
- Keep the production HTML limited to real WeChat `mp-common-profile` tags. Never replace them with webpage-simulated cards.
- Local browsers do not render WeChat native tags such as `mp-common-profile`; the official editor/WeChat preview is the real rendering environment. Do not treat a blank local area as a missing card.

## Title And Header

- Main visible title in the HTML body: `每日硬科技资讯`.
- Date line: `YYYY.MM.DD`, using the article date.
- Disclaimer line under date, same small grey style: `本文不构成个人投资与求职建议，不代表平台观点`.
- Generate a separate public-account title suggestion for the user. Do not place that auto-summary title inside the HTML body. Do not prefix it with `今日硬科技：`.

Header template:

```html
<meta charset="UTF-8">
<section style="box-sizing:border-box; max-width:100%; margin:0 auto; padding:0; background:#ffffff; font-family:-apple-system,BlinkMacSystemFont,'Helvetica Neue','PingFang SC','Microsoft YaHei',Arial,sans-serif; color:#222222;">
  <section style="box-sizing:border-box; margin:0 12px; padding:0; line-height:0; font-size:0;">&nbsp;</section>
  <section style="box-sizing:border-box; margin:0 12px; padding:0; line-height:0; font-size:0;">&nbsp;</section>
  <section style="box-sizing:border-box; margin:0 0 26px; padding:0 12px; text-align:center;">
    <h1 style="margin:0; padding:0; font-size:26px; line-height:1.5; font-weight:800; color:#073B8E;">每日硬科技资讯</h1>
    <p style="margin:6px 0 0; padding:0; font-size:13px; line-height:1.8; color:#8A94A6; letter-spacing:1px;">DATE_HERE</p>
    <p style="margin:2px 0 0; padding:0; font-size:13px; line-height:1.8; color:#8A94A6; letter-spacing:1px;">本文不构成个人投资与求职建议，不代表平台观点</p>
    <section style="box-sizing:border-box; margin:10px auto 0; padding:0; width:72px; height:3px; background:#D9A21B; line-height:0; font-size:0;"></section>
  </section>
```

## Follow Block

Place this block after the title block and before section `01`.

- First line: `⭐ 关注超级转行，好资讯不错过 ⭐`
- Place the native `超级转行` card immediately after the first line.
- Second line: `⭐ 关注我，观察全球硬科技 ⭐`
- Place the native `程安AnnCheng` card immediately after the second line.
- Keep exactly one native card for each account and preserve this order: first line → 超级转行 card → second line → 程安AnnCheng card.
- Do not create a fake webpage card for either account in the production HTML.
- The parameters below were verified on 2026-07-10 against published account articles: `超级转行` at `https://mp.weixin.qq.com/s/rj8un-DaisN2LA852kf9HQ` and `程安AnnCheng` at `https://mp.weixin.qq.com/s/A9Mn6uxifRKgwmrgBM6EHw`.

```html
<section style="box-sizing:border-box; margin:0 16px 32px; padding:0;">
  <p style="margin:0 0 14px; padding:0; text-align:center; font-size:16px; line-height:28px; font-weight:700; color:#C13A5B;">⭐ 关注超级转行，好资讯不错过 ⭐</p>
  <section style="box-sizing:border-box; margin:0 0 24px; padding:0;">
    <mp-common-profile class="custom_select_card mp_profile_iframe mp_common_widget" data-pluginname="mp-common-profile" data-from="0" data-id="MzY5ODM2ODU4Mg==" data-alias="" data-headimg="http://mmbiz.qpic.cn/sz_mmbiz_png/5bicRFHKhr6hlmiazBFUvVGJfIFyUglkAHSibYMzP1PiaDLl3tiaInGo1PTgulVHv0xlSDlHM8U5BM9niaLg0w2rPRiaFrm2qHSqIweZEXDjKhslbY/0?wx_fmt=png" data-nickname="超级转行" data-signature="欢迎关注超级转行SuperCareer！我们是一个专注于开发AI、机器人、低空经济等前沿科技的职场AI知识平台，帮零基础小白看懂硬科技。提供简历代看、工作内推、求职辅导、社群答疑、线下活动等一站式求职解决方案。客服：Mandy07110" data-service_type="1"></mp-common-profile>
  </section>
  <p style="margin:0 0 14px; padding:0; text-align:center; font-size:16px; line-height:28px; font-weight:700; color:#C13A5B;">⭐ 关注我，观察全球硬科技 ⭐</p>
  <section style="box-sizing:border-box; margin:0; padding:0;">
    <mp-common-profile class="custom_select_card mp_profile_iframe mp_common_widget" data-pluginname="mp-common-profile" data-from="0" data-id="MzYzMjg0NDM2NQ==" data-alias="" data-headimg="http://mmbiz.qpic.cn/sz_mmbiz_png/H4wgaXT5CU0bLYp07XFyIc6G31fk9ubwLyHnbQcM9ibiaMcibjX6EZKDUUKYHZfn42RicoIctAeMP7Dm7ia2KtNk3CHcl4g37ia91mFaQqNM5JROE/0?wx_fmt=png" data-nickname="程安AnnCheng" data-signature="一个热爱硬科技的普通文科女生🍄野生博主&#10;“Don’t Panic.不要恐慌”《银河系漫游指南》&#10;全网40万粉丝 联系我Mandy07110&#10;副业：职场AI知识平台 @超级转行&#10;正职：阿联酋Multi Level Group中国负责人" data-service_type="1"></mp-common-profile>
  </section>
</section>
<section style="box-sizing:border-box; margin:0 12px 16px; padding:0; line-height:0; font-size:0;">&nbsp;</section>
```

### Local Preview Boundary

- The production files `article_for_wechat.html` and `article_for_wechat_YYYY-MM-DD.html` must keep only the two native tags above, even if local preview shows blank areas.
- If the user explicitly requests locally visible cards, create a separate clearly named preview file such as `article_for_wechat_local_preview.html`. Simulated cards are allowed only in that preview-only file and must use the verified avatar, nickname, and signature data above.
- Never copy simulated preview markup back into either production HTML file. Tell the user that only the official WeChat editor or WeChat preview can render the true native cards.

## Section Layout

Each news item is one section. Use numbered section headings `01`, `02`, `03` and so on.

- Generate a short section subtitle from the item, 12-24 Chinese characters when possible.
- The subtitle is for scanning only; do not rewrite the body.
- Use blue numbers, thin grey horizontal line, blue subtitle, and gold short underline.

```html
<section style="box-sizing:border-box; margin:0 0 44px; padding:0;">
  <section style="box-sizing:border-box; margin:34px 0 20px; padding:0;">
    <section style="box-sizing:border-box; margin:0 0 0; padding:0; display:flex; align-items:flex-end;">
      <span style="display:inline-block; font-size:50px; line-height:0.9; font-style:italic; font-weight:300; color:#0A7BD8;">SECTION_NUMBER</span>
      <section style="flex:1; height:1px; background:#C9D4E2; margin:0 0 8px 10px; padding:0; line-height:0; font-size:0;"></section>
    </section>
    <p style="margin:8px 0 0; padding:0; font-size:17px; line-height:28px; font-weight:700; color:#073B8E;">SECTION_SUBTITLE</p>
    <section style="box-sizing:border-box; margin:8px 0 0; padding:0; width:34px; height:3px; background:#D9A21B; line-height:0; font-size:0;"></section>
  </section>
  <p style="margin:0 0 18px; padding:0; font-size:15px; line-height:30px; color:#252B33;">BODY_PARAGRAPH</p>
  <p style="margin:0 0 18px; padding:0; font-size:13px; line-height:24px; color:#8A94A6;">[INDEX] 来源 · 标题 · 日期</p>
</section>
```

Wrap all news sections in:

```html
<section style="box-sizing:border-box; margin:0 16px; padding:0;">
  NEWS_SECTIONS_HERE
</section>
```

## Editorial Bolding

Use one `<strong>` highlight per news section by default.

- Choose what the reader should remember, not what appears first.
- Priority: conclusion / impact / judgment > key fact > background.
- Prefer sentences containing signals such as `这意味着`, `标志着`, `属于`, `反映的是`, `正在推动`, `核心增量`, `关键能力`, `成本将`, `风险在于`.
- Do not default to the first sentence. If the first sentence is just date, place, event name, or stock-price movement, choose the later conclusion sentence.
- Do not bold isolated fragments: standalone dates, percentages, stock codes, company names, or amounts.
- If bolding a metric, include context: `涨超8%，市值1万亿元，成为科创板首只市值突破1万亿元的个股。`
- Keep each highlight as one complete semantic phrase, usually 18-80 Chinese characters.
- If the key phrase includes an inline link, wrap the whole phrase in `<strong>`:

```html
<strong>华为开源盘古920亿参数的<a href="SOURCE_URL" target="_blank" data-linktype="2" style="color:#0A7BD8; text-decoration:underline;">openPangu-2.0-Flash模型</a>正式开源上线。</strong>
```

## Inline Links

Add one Wall-Street-Journal-style underlined body link per news section when a reliable source link exists.

- Link only text already present in the body: a company name, regulation name, model name, technology term, or source-title phrase.
- Use the section's matched `mp.weixin.qq.com` source URL.
- Keep source rows and the final information index even when inline links exist.
- Use this exact stable pattern:

```html
<a href="SOURCE_URL" target="_blank" data-linktype="2" style="color:#0A7BD8; text-decoration:underline;">关键词</a>
```

## Source Rows And Information Index

Each section needs a grey source row:

```html
<p style="margin:0 0 18px; padding:0; font-size:13px; line-height:24px; color:#8A94A6;">[INDEX] 来源 · 标题 · 日期</p>
```

Add the final information index at the end:

```html
<section style="box-sizing:border-box; margin:22px 16px 0; padding:0; font-size:14px; line-height:2.1; word-break:break-all;">
  <p style="margin:0 0 10px; font-size:13px; color:#8A94A6; font-weight:700; letter-spacing:1px;">— 信息索引 —</p>
  <p style="margin:0 0 8px;">
    <span style="display:inline-block; margin:0 6px 0 0; font-size:11px; line-height:1; color:#8A94A6; vertical-align:super;">[INDEX]</span>
    <a href="SOURCE_URL" target="_blank" data-linktype="2" style="color:#073B8E; text-decoration:none; font-size:14px; line-height:2.2;">文章标题</a>
  </p>
</section>
```

## Validation Checklist

Before finishing, verify:

- The current and dated HTML outputs are identical when both exist.
- The two follow lines appear once each.
- `mp-common-profile` appears exactly twice in production HTML.
- `data-id="MzY5ODM2ODU4Mg=="` appears exactly once with `data-nickname="超级转行"`.
- `data-id="MzYzMjg0NDM2NQ=="` appears exactly once with `data-nickname="程安AnnCheng"`.
- The DOM order is first follow line → 超级转行 card → second follow line → 程安AnnCheng card.
- No fake webpage account card appears in either production HTML file.
- No `<script>`, `<style>`, `javascript:`, `border-bottom`, or non-`mp.weixin.qq.com/s/` content links appear.
- The number of underlined body links, source rows, and information-index entries matches the intended source mapping.
- Bolding is editorial, not mechanical: no `<strong>6月</strong>`, `<strong>2026年</strong>`, or other isolated fragments.
