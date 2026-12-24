// Run with Node.js 22.6+ using: node --test fetch-news.test.cjs
const assert = require('node:assert/strict');
const { spawnSync } = require('node:child_process');
const path = require('node:path');
const test = require('node:test');

const cli = path.join(__dirname, 'fetch-news.ts');

for (const format of ['rss', 'atom', 'youtube']) {
  test(`${format}: a malformed date does not discard valid items from a feed`, () => {
    const runner = `
      const cli = ${JSON.stringify(cli)};
      const format = ${JSON.stringify(format)};
      const recent = new Date().toISOString();
      const entries = [
        ['First valid', recent],
        ['Malformed', 'not-a-date'],
        ['Too old', '2000-01-01T00:00:00Z'],
        ['Last valid', recent],
        ['Missing date', ''],
      ];
      globalThis.fetch = async (url) => {
        url = String(url);
        let xml = '<feed></feed>';
        if (format === 'rss' && url === 'https://huggingface.co/blog/feed.xml') {
          xml = '<rss><channel>' + entries.map(([title, date], i) =>
            '<item><title>' + title + '</title><link>https://example.invalid/' + i +
            '</link><pubDate>' + date + '</pubDate></item>').join('') + '</channel></rss>';
        }
        if (format === 'atom' && url === 'https://simonwillison.net/atom/everything/') {
          xml = '<feed>' + entries.map(([title, date], i) =>
            '<entry><title>' + title + '</title><link href="https://example.invalid/' + i +
            '"/><updated>' + date + '</updated></entry>').join('') + '</feed>';
        }
        if (format === 'youtube' &&
            url === 'https://www.youtube.com/feeds/videos.xml?channel_id=UCZHmQk67mSJgfCCTn7xBfew') {
          xml = '<feed>' + entries.map(([title, date], i) =>
            '<entry><title>' + title + '</title><yt:videoId>video' + i +
            '</yt:videoId><published>' + date + '</published></entry>').join('') + '</feed>';
        }
        return new Response(xml);
      };
      process.argv = ['node', cli, '--sources', format === 'youtube' ? 'youtube' : 'rss'];
      require(cli);
    `;
    const result = spawnSync(process.execPath, ['--experimental-strip-types', '-e', runner], {
      encoding: 'utf8',
    });
    assert.equal(result.status, 0, result.stderr);
    const output = JSON.parse(result.stdout);
    assert.equal(output.errors, undefined);
    assert.equal(output.totalItems, 3);
    assert.deepEqual(output.items.map(item => item.title).sort(), ['First valid', 'Last valid', 'Missing date']);
  });
}
