/* eslint-disable @typescript-eslint/no-require-imports */
/* global document, location, innerWidth */
const assert = require('node:assert/strict')
const fs = require('node:fs')
const path = require('node:path')
const { chromium } = require('playwright-core')

const baseUrl = process.env.APP_URL ?? 'http://127.0.0.1:5199/'
const dataRoot = path.resolve(__dirname, '../../../data')
const index = JSON.parse(fs.readFileSync(path.join(dataRoot, 'webs/index.json'), 'utf8'))
const unitWebs = [
  'aiguillon-cove',
  'brouage-mudflat',
  'seine-southern-channel',
  'chatham-rise',
  'hauraki-gulf',
  'taputeranga-reef',
  'white-river-peatland-soils',
  'chesapeake-bay',
  'gironde-estuary',
  'ex-arable-heathland-succession',
  'shortgrass-prairie',
  'french-frigate-shoals',
  'broadstone-stream',
  'yellow-river-estuary',
  'culbin-sands-lagoon',
  'icelandic-waters-ecopath',
]

function webData(id) {
  for (const biome of fs.readdirSync(path.join(dataRoot, 'webs'))) {
    const file = path.join(dataRoot, 'webs', biome, `${id}.json`)
    if (fs.existsSync(file)) return JSON.parse(fs.readFileSync(file, 'utf8'))
  }
  throw new Error(`Missing web data: ${id}`)
}

async function loadWeb(page, id) {
  const web = webData(id)
  await page.goto(`${baseUrl}#/web/${id}`)
  await page.waitForFunction(
    (name) => document.querySelector('aside h2')?.textContent === name,
    web.meta.name,
  )
  await page.waitForSelector('ul[aria-label="Species list"] button')
  return web
}

async function focusNode(page, name) {
  const button = page
    .locator('ul[aria-label="Species list"]')
    .getByRole('button', { name, exact: true })
  await button.focus()
  await page.keyboard.press('Enter')
}

async function removeNode(page, id, name) {
  await loadWeb(page, id)
  await page.getByRole('button', { name: 'Simulate a removal', exact: true }).click()
  await focusNode(page, name)
  await page.getByRole('button', { name: 'Remove another species' }).waitFor({ timeout: 30000 })
}

async function checkPins(page, width, height) {
  await page.setViewportSize({ width, height })
  await page.goto(baseUrl)
  await page.waitForSelector('svg.rsm-atlas g[role=button]')
  await page.locator('svg.rsm-atlas').scrollIntoViewIfNeeded()
  const result = await page.evaluate(() => {
    const groups = [...document.querySelectorAll('svg.rsm-atlas g[role=button]')]
    const wrong = []
    for (const group of groups) {
      const body = group.querySelectorAll('circle')[1].getBoundingClientRect()
      const hit = document
        .elementFromPoint(body.x + body.width / 2, body.y + body.height / 2)
        ?.closest('g[role=button]')
      if (hit !== group) {
        wrong.push([
          group.getAttribute('aria-label'),
          hit?.getAttribute('aria-label') || document.elementFromPoint(body.x, body.y)?.tagName,
        ])
      }
    }
    const map = document.querySelector('svg.rsm-atlas').getBoundingClientRect()
    const unitsToPixels = map.width / 1000
    const far = []
    let moved = 0
    for (const group of groups) {
      const id = group.getAttribute('data-web-id')
      const dot = document.querySelector(`[data-site-for="${id}"] circle`)
      if (!dot) continue
      moved++
      const a = group.querySelectorAll('circle')[1].getBoundingClientRect()
      const b = dot.getBoundingClientRect()
      const distance = Math.hypot(a.x + a.width / 2 - (b.x + b.width / 2), a.y + a.height / 2 - (b.y + b.height / 2))
      if (distance > 3 * 14 * unitsToPixels + 1) far.push([id, Math.round(distance)])
    }
    return { count: groups.length, wrong, moved, far }
  })
  assert.equal(result.count, index.webs.length)
  assert.deepEqual(result.wrong, [])
  assert.deepEqual(result.far, [])
  console.log(`Map pins at ${width}px: ${result.count}/${result.count} centres hit the correct pin`)
  console.log(`Map pins at ${width}px: ${result.moved} moved pins are within three pin widths of their site dots`)
}

async function run() {
  const browser = await chromium.launch(
    process.env.CHROME_PATH
      ? { executablePath: process.env.CHROME_PATH, headless: true }
      : { channel: 'chrome', headless: true },
  )
  try {
    const page = await browser.newPage()
    const errors = []
    page.on('pageerror', (error) => errors.push(error.message))
    page.on('console', (message) => {
      if (message.type() === 'error') errors.push(message.text())
    })

    await removeNode(page, 'bamboung', 'Phytoplankton')
    const more = page.locator('aside button').filter({ hasText: /^\+\d+ more$/ })
    while ((await more.count()) > 0) await more.first().click()
    const bamboung = await page.locator('aside').innerText()
    assert.match(bamboung, /Bonga shad lost 70% of its food/)
    assert.match(bamboung, /Shrimps lost 70% of its food/)
    console.log('Cascade final losses: Bonga shad and Shrimps show 70%')

    await removeNode(page, 'apalachicola-bay-ewe', 'Worms, clams & other small bottom animals')
    while ((await more.count()) > 0) await more.first().click()
    const apalachicola = await page.locator('aside').innerText()
    assert.match(apalachicola, /Red drum lost 16% of its food/)
    console.log('Cascade final-loss list: Red drum shows 16%')

    await removeNode(page, 'australian-brown-web', 'Kangaroos')
    const australian = await page.locator('aside').innerText()
    assert.match(australian, /The hardest hit, Dingo, lost 50% of its food/)
    console.log('Cascade hardest-hit sentence: Dingo shows final 50% loss')

    await loadWeb(page, 'moreton-bay')
    await page.evaluate(() => {
      location.hash = '#/web/serengeti'
    })
    await page.waitForFunction(() =>
      /Serengeti/.test(document.querySelector('aside h2')?.textContent || ''),
    )
    await page.getByRole('button', { name: 'Simulate a removal', exact: true }).click()
    await focusNode(page, 'Maasai giraffe')
    await page.getByText('Cascade effects', { exact: true }).waitFor()
    await page.goBack()
    await page.waitForFunction(
      () => document.querySelector('aside h2')?.textContent === 'Moreton Bay',
    )
    const restored = await page.locator('aside').innerText()
    assert.doesNotMatch(restored, /giraffe removed|Cascade effects/i)
    console.log('Browser Back during removal: Moreton Bay shows no Serengeti result')

    await page.setViewportSize({ width: 390, height: 844 })
    await loadWeb(page, 'serengeti')
    await page.locator('canvas').waitFor()
    const phone = await page.evaluate(() => {
      const canvas = document.querySelector('canvas').getBoundingClientRect()
      const aside = document.querySelector('aside').getBoundingClientRect()
      return {
        viewport: innerWidth,
        document: document.documentElement.scrollWidth,
        canvasWidth: canvas.width,
        canvasHeight: canvas.height,
        canvasBottom: canvas.bottom,
        asideWidth: aside.width,
        asideTop: aside.top,
      }
    })
    assert.equal(phone.document, phone.viewport)
    assert.ok(phone.canvasWidth >= 320)
    assert.ok(phone.canvasHeight >= 320)
    assert.equal(phone.asideWidth, phone.viewport)
    assert.ok(phone.asideTop >= phone.canvasBottom - 1)
    console.log('Phone web layout:', phone)

    await page.setViewportSize({ width: 1440, height: 900 })
    await loadWeb(page, 'serengeti')
    const desktopCanvas = await page.locator('canvas').evaluate((canvas) => canvas.getBoundingClientRect().width)
    assert.ok(desktopCanvas > 500)
    console.log(`Desktop web canvas: ${desktopCanvas}px wide`)

    await checkPins(page, 1440, 1300)
    await checkPins(page, 390, 844)

    await page.setViewportSize({ width: 1440, height: 1300 })
    await page.goto(baseUrl)
    await page.waitForSelector('svg.rsm-atlas g[role=button]')
    const firstBody = page.locator('svg.rsm-atlas g[role=button] circle').nth(1)
    const defaultWidth = await firstBody.evaluate((circle) => circle.getBoundingClientRect().width)
    for (let i = 0; i < 4; i++) await page.getByRole('button', { name: 'Zoom in' }).click()
    await page.waitForTimeout(200)
    const maximumWidth = await firstBody.evaluate((circle) => circle.getBoundingClientRect().width)
    assert.ok(Math.abs(defaultWidth - maximumWidth) < 0.05)
    console.log(`Zoom-independent pin width: ${defaultWidth.toFixed(2)}px / ${maximumWidth.toFixed(2)}px`)

    for (const id of ['north-sea-1981-ecopath', 'gironde-estuary', 'celtic-sea-shelf', 'broadstone-stream']) {
      const entry = index.webs.find((web) => web.id === id)
      await page.goto(baseUrl)
      const body = page.locator(`g[aria-label="Open the ${entry.name} food web"] circle`).nth(1)
      await body.waitFor()
      const box = await body.boundingBox()
      await page.mouse.click(box.x + box.width / 2, box.y + box.height / 2)
      await page.waitForFunction((webId) => location.hash === `#/web/${webId}`, id)
    }
    console.log('Real mouse clicks: North Sea, Gironde, Celtic Sea and Broadstone open correctly')

    await page.goto(baseUrl)
    await page.getByRole('button', { name: /^Estuary / }).click()
    const filter = await page.evaluate(() => {
      const groups = [...document.querySelectorAll('svg.rsm-atlas g[role=button]')]
      const dimmed = groups.filter((group) => group.getAttribute('aria-hidden') === 'true')
      const visible = groups.filter((group) => group.getAttribute('aria-hidden') !== 'true')
      const wrong = []
      for (const group of visible) {
        const body = group.querySelectorAll('circle')[1].getBoundingClientRect()
        const hit = document
          .elementFromPoint(body.x + body.width / 2, body.y + body.height / 2)
          ?.closest('g[role=button]')
        if (hit !== group) wrong.push(group.getAttribute('aria-label'))
      }
      return {
        dimmed: dimmed.length,
        pointerDisabled: dimmed.every((group) => group.getAttribute('pointer-events') === 'none'),
        wrong,
      }
    })
    assert.ok(filter.dimmed > 0)
    assert.ok(filter.pointerDisabled)
    assert.deepEqual(filter.wrong, [])
    console.log(`Biome filter: ${filter.dimmed} faded pins cannot intercept clicks`)

    for (const id of unitWebs) {
      const web = await loadWeb(page, id)
      const node = web.nodes.find((item) => typeof item.metrics?.biomass === 'number')
      await focusNode(page, node.displayName)
      await page.getByText('Scientific details', { exact: true }).click()
      const labels = await page.locator('aside dt').allTextContents()
      assert.ok(labels.includes(`Biomass (${web.meta.biomassUnit})`), `${id} biomass label`)
    }
    console.log(`Biomass units: ${unitWebs.length}/${unitWebs.length} source-specific labels shown`)

    await loadWeb(page, 'terminos-seagrass-mangrove')
    await focusNode(page, 'Western Atlantic seabream')
    assert.match(await page.locator('aside').innerText(), /Archosargus rhomboidalis/)
    await page.goto(`${baseUrl}#/species/pinfish`)
    await page.getByRole('heading', { name: 'Pinfish', exact: true }).waitFor()
    const pinfish = await page.locator('main').innerText()
    assert.match(pinfish, /Appears in 2 ecosystems/)
    assert.doesNotMatch(pinfish, /Términos|Archosargus/)
    await page.goto(`${baseUrl}#/species/western-atlantic-seabream`)
    await page.getByRole('heading', { name: 'Western Atlantic seabream', exact: true }).waitFor()
    const seabream = await page.locator('main').innerText()
    assert.match(seabream, /Appears in 1 ecosystem/)
    assert.match(seabream, /Términos/)
    assert.match(seabream, /Archosargus rhomboidalis/)
    console.log('Species pages: pinfish and western Atlantic seabream remain distinct')

    await page.setViewportSize({ width: 1100, height: 700 })
    await loadWeb(page, 'serengeti')
    await page.getByRole('button', { name: 'Pause motion', exact: true }).click()
    await page.mouse.move(0, 0)
    await page.waitForTimeout(500)
    const canvasBox = await page.locator('canvas').boundingBox()
    const cameraSample = {
      clip: {
        x: canvasBox.x + canvasBox.width * 0.72,
        y: canvasBox.y + canvasBox.height * 0.46,
        width: 40,
        height: 40,
      },
    }
    const fitted = await page.screenshot(cameraSample)
    await page.goto(`${baseUrl}#/web/serengeti?focus=lion`)
    await page.waitForFunction(() => document.querySelector('aside h2')?.textContent === 'Lion')
    const pauseAfterDeepLink = page.getByRole('button', { name: 'Pause motion', exact: true })
    if (await pauseAfterDeepLink.count()) await pauseAfterDeepLink.click()
    await page.getByRole('button', { name: '← Back to full web', exact: true }).click()
    await page.waitForFunction(() => document.querySelector('aside h2')?.textContent === 'Serengeti')
    await page.mouse.move(0, 0)
    await page.waitForTimeout(700)
    const cleared = await page.screenshot(cameraSample)
    if (!fitted.equals(cleared)) {
      fs.writeFileSync(path.resolve(__dirname, '../../../.checkpoint-tools/fitted-camera.png'), fitted)
      fs.writeFileSync(path.resolve(__dirname, '../../../.checkpoint-tools/cleared-camera.png'), cleared)
    }
    assert.ok(fitted.equals(cleared), 'clearing a deep-linked focus must restore the fitted camera')
    console.log('Deep-linked focus: clearing restores the fitted 1100px camera view')

    await page.goto(`${baseUrl}#/species/brown-shrimp`)
    await page.getByRole('heading', { name: 'Brown shrimp', exact: true }).waitFor()
    const brownShrimp = await page.locator('main').innerText()
    assert.match(brownShrimp, /Related pages/i)
    assert.match(brownShrimp, /Estuarine shrimp/)
    assert.match(brownShrimp, /Shrimps/)
    await page.goto(`${baseUrl}#/species/antarctic-krill`)
    await page.getByRole('heading', { name: 'Antarctic krill', exact: true }).waitFor()
    const antarcticKrill = await page.locator('main').innerText()
    assert.match(antarcticKrill, /Appears in 3 ecosystems/)
    assert.match(antarcticKrill, /Related pages[\s\S]*Krill/i)
    await page.goto(`${baseUrl}#/species/european-rabbit`)
    await page.getByRole('heading', { name: 'European rabbit', exact: true }).waitFor()
    assert.match(await page.locator('main').innerText(), /Appears in 2 ecosystems/)
    console.log('Species index: overlaps link without merging; normalized variants join')

    await page.goto(`${baseUrl}#/about`)
    await page.waitForFunction(() => document.querySelector('main')?.textContent?.includes('How this atlas works'))
    const about = await page.locator('main').innerText()
    for (const name of ['Mangal', 'GATEWAy', 'EcoBase', 'GlobalWeb', 'Netzschleuder']) {
      assert.ok(about.includes(name), `About credits ${name}`)
    }
    assert.match(about, /own fieldwork supplied every feeding link/)
    assert.match(about, /East Bass Strait \(1994 model\)/)
    assert.match(about, /Ross Sea continental shelf/)
    console.log('About: generated names, five databases and the fieldwork badge rule are consistent')

    await page.goto(baseUrl)
    await page.getByRole('button', { name: 'Grid', exact: true }).click()
    const cardCopy = await page.locator('main').innerText()
    assert.match(cardCopy, /species and groups/)
    assert.doesNotMatch(cardCopy, /\d+ functional groups/)
    await page.getByRole('button', { name: 'Map', exact: true }).click()

    for (const id of ['azerbaijan-tetrapod-mosaic', 'uvea-atoll']) {
      const entry = index.webs.find((web) => web.id === id)
      const pin = page.locator(`g[aria-label="Open the ${entry.name} food web"]`)
      await pin.focus()
      const card = page.locator('.map-hover-card')
      await card.waitFor()
      const bounds = await card.evaluate((group) => {
        const cardRect = group.querySelector('rect').getBoundingClientRect()
        const mapRect = document.querySelector('svg.rsm-atlas').getBoundingClientRect()
        return {
          left: cardRect.left,
          right: cardRect.right,
          mapLeft: mapRect.left,
          mapRight: mapRect.right,
          overflow: [...group.querySelectorAll('text')].filter((text) => {
            const box = text.getBoundingClientRect()
            return box.left < cardRect.left - 1 || box.right > cardRect.right + 1 ||
              box.top < cardRect.top - 1 || box.bottom > cardRect.bottom + 1
          }).map((text) => ({ text: text.textContent, box: text.getBoundingClientRect().toJSON(), card: cardRect.toJSON() })),
          textInside: [...group.querySelectorAll('text')].every((text) => {
            const box = text.getBoundingClientRect()
            return box.left >= cardRect.left - 1 && box.right <= cardRect.right + 1 &&
              box.top >= cardRect.top - 1 && box.bottom <= cardRect.bottom + 1
          }),
        }
      })
      assert.ok(bounds.left >= bounds.mapLeft - 1 && bounds.right <= bounds.mapRight + 1, `${id} card stays on map`)
      assert.ok(bounds.textInside, `${id} card contains all text: ${JSON.stringify(bounds.overflow)}`)
    }
    console.log('Map cards: long text wraps and edge cards remain inside the map')

    await page.setViewportSize({ width: 1100, height: 700 })
    await loadWeb(page, 'icelandic-waters-ecopath')
    const badge = page.locator('.group\\/prov').first()
    await badge.hover()
    const tooltip = page.getByRole('tooltip').first()
    const tooltipBox = await tooltip.boundingBox()
    const asideBox = await page.locator('aside').boundingBox()
    assert.ok(tooltipBox.y >= asideBox.y)
    assert.ok(tooltipBox.x + tooltipBox.width <= 1100)
    const horizontalOverflow = await page.locator('aside').evaluate((aside) => aside.scrollWidth - aside.clientWidth)
    assert.ok(horizontalOverflow <= 1)
    console.log('Badge tooltip: opens downward, stays on screen and causes no sideways scroll')

    await loadWeb(page, 'lake-qiandaohu')
    assert.match(await page.getByRole('link', { name: 'Primary source →' }).getAttribute('href'), /10\.1016\/j\.ecolmodel\.2006\.11\.028/)
    assert.match(await page.getByRole('link', { name: 'Machine-readable data →' }).getAttribute('href'), /mangal\.io\/api\/v2\/network\/1473/)
    console.log('Sources: readable paper and machine-readable data are separate links')

    assert.deepEqual(errors, [])
    console.log('Browser console/page errors: 0')
  } finally {
    await browser.close()
  }
}

run().catch((error) => {
  console.error(error)
  process.exit(1)
})
