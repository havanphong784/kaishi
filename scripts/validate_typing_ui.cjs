// Run with Playwright on NODE_PATH, after validate_typing_deck.py.
const fs = require('node:fs');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const assert = require('node:assert/strict');
const { chromium } = require('playwright');

(async () => {
  const qa = path.resolve(__dirname, '../dist/kaishi-qa');
  const fixtures = JSON.parse(fs.readFileSync(path.join(qa, 'fixtures.json'), 'utf8'));
  const browser = await chromium.launch({headless:true,executablePath:process.env.PLAYWRIGHT_CHROMIUM_PATH || '/usr/bin/chromium'});
  const page = await browser.newPage({viewport:{width:760,height:850}});
  const failures = [];
  page.on('pageerror', error => failures.push(error.message));
  const front = () => page.goto(pathToFileURL(path.join(qa, 'front.html')).href);
  let checks = 0;
  try {
    for (const fallback of [false,true]) {
      for (const answer of Object.keys(fixtures)) {
        await front();
        assert.equal(await page.locator('.kaishi-meaning').innerText(),'Tiếng Nhật');
        assert.equal(await page.locator('#kaishi-answer').count(),0);
        await page.locator('#typeans').fill(answer);
        if (fallback) await page.evaluate(() => {delete window.__kaishiTyping; sessionStorage.clear();});
        await page.setContent(fixtures[answer]);
        const expectedCorrect = ['日本語','にほんご','ニホンゴ','ﾆﾎﾝｺﾞ',' にほんご '].includes(answer);
        const status = await page.locator('#kaishi-result-label').innerText();
        assert.equal(status, expectedCorrect ? 'Đúng' : answer ? 'Chưa đúng' : '', JSON.stringify({answer,fallback}));
        assert.equal(await page.locator('#kaishi-result').isVisible(),Boolean(answer));
        assert.equal(await page.locator('#kaishi-your-answer').isVisible(),Boolean(answer) && !expectedCorrect);
        assert.equal(await page.locator('#kaishi-expected-word').innerText(),'日本語');
        assert.equal(await page.locator('#kaishi-expected-reading').innerText(),'にほんご');
        assert.equal(await page.locator('#kaishi-native-comparison').isVisible(),false);
        checks++;
      }
    }
    await front();
    await page.locator('#kaishi-hint summary').click();
    await page.waitForFunction(() => window.__kaishiTyping.hinted);
    await page.locator('#typeans').fill('にほんご');
    await page.setContent(fixtures['にほんご']);
    assert.equal(await page.locator('#kaishi-result-label').innerText(),'Đúng · có gợi ý');
    checks++;

    await front();
    const ime = await page.locator('#typeans').evaluate(input => {
      let calls = 0;
      input.addEventListener('keydown',() => calls++);
      input.dispatchEvent(new CompositionEvent('compositionstart'));
      input.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',bubbles:true,isComposing:true}));
      const whileComposing = calls;
      input.dispatchEvent(new CompositionEvent('compositionend'));
      input.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',bubbles:true}));
      return {whileComposing,afterCommit:calls};
    });
    assert.deepEqual(ime,{whileComposing:0,afterCommit:1});
    checks++;

    // A cached answer from another note must never be graded as the current answer.
    await page.evaluate(() => {
      const stale={key:'another-card',answer:'日本語',hinted:false};
      window.__kaishiTyping=stale;
      sessionStorage.setItem('kaishi-vi-ja-answer',JSON.stringify(stale));
    });
    await page.setContent(fixtures['にほんこ']);
    assert.equal(await page.locator('#kaishi-result-label').innerText(),'Chưa đúng');
    checks++;

    for (const width of [320,760]) {
      await page.setViewportSize({width,height:900});
      await front();
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth),true,'Front overflow at '+width);
      if (width===760) await page.screenshot({path:path.join(qa,'front.png'),fullPage:true});
      await page.locator('#typeans').fill('にほんご');
      await page.setContent(fixtures['にほんご']);
      const picture = page.locator('.kaishi-picture img');
      await picture.waitFor({state:'visible'});
      await page.waitForFunction(() => Array.from(document.querySelectorAll('.kaishi-picture img')).every(img => img.complete && img.naturalWidth > 0));
      assert.equal(await picture.evaluate(img => Boolean(img.closest('details'))),false);
      assert.equal(await page.locator('.kaishi-instruction, .kaishi-header, .kaishi-eyebrow, .kaishi-note').count(),0);
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth),true,'Back overflow at '+width);
      if (width===760) await page.screenshot({path:path.join(qa,'back.png'),fullPage:true});
      await page.locator('body').evaluate(body => body.classList.add('nightMode'));
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth),true,'Dark-mode overflow at '+width);
      if (width===320) await page.screenshot({path:path.join(qa,'mobile-dark.png'),fullPage:true});
      checks+=3;
    }
    assert.deepEqual(failures,[],'Browser errors');
    const report = {checks, browser:'Chromium',javascript_errors:failures, kana_and_kanji:true, unicode_normalization:true, native_comparison_fallback:true, ime_commit_safe:true, stale_answer_protection:true, hint_tracking:true, images_visible_without_expanding:true, unnecessary_instructions_removed:true, responsive_widths:[320,760], light_and_dark_modes:true};
    fs.writeFileSync(path.join(qa,'ui-validation.json'),JSON.stringify(report,null,2));
    console.log(JSON.stringify(report,null,2));
  } finally {
    await browser.close();
  }
})().catch(error => {console.error(error);process.exitCode=1;});
