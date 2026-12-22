// Makes the "Through the Atari" version of every released song: the song itself, played the
// way an Atari 2600 can play a recording, by setting its volume to one of 16 levels about
// 7,850 times a second. The conversion is Song to Atari's (../song-to-atari), which has to be
// beside this folder. Needs ffmpeg.
//
//   node tools/to_atari.mjs                 make what is missing or out of date
//   node tools/to_atari.mjs last-spur et    only these songs
//   node tools/to_atari.mjs --sound singing one of Song to Atari's versions: speech, singing, band, plain
//   node tools/to_atari.mjs --check         change nothing; fail if a song is missing or out of date
//
// Writes atari/<slug>/<song>.mp3, and atari/atari.json, which lists them for tools/site.py and
// for Switchbox Radio. songs.json can give one song its own sound: "atari": "singing".
import { execFile, spawn } from 'node:child_process';
import { createHash } from 'node:crypto';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { promisify } from 'node:util';
import { Worker, isMainThread, parentPort, workerData } from 'node:worker_threads';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), KIT = process.env.SONG_TO_ATARI || path.resolve(ROOT, '../song-to-atari');
const OUT = path.join(ROOT, 'atari'), LIST = path.join(OUT, 'atari.json'), RATE = 44100, run = promisify(execFile);
const LOUD = -14, PEAK = -1;                          // as loud as the songs, and never clipped

const feed = (args, input) => new Promise((yes, no) => {
  const p = spawn('ffmpeg', ['-hide_banner', '-v', 'error', '-y', ...args]), out = []; let err = '';
  p.stdout.on('data', (d) => out.push(d)); p.stderr.on('data', (d) => { err += d; }); p.on('error', no); p.stdin.on('error', () => {});
  p.on('close', (code) => (code ? no(new Error(err.trim())) : yes(Buffer.concat(out)))); p.stdin.end(input);
});
async function loudness(file) {
  const { stderr } = await run('ffmpeg', ['-hide_banner', '-i', file, '-af', 'loudnorm=print_format=json', '-f', 'null', '-'], { maxBuffer: 1 << 26 });
  const m = JSON.parse(stderr.slice(stderr.lastIndexOf('{'), stderr.lastIndexOf('}') + 1)); return { loud: +m.input_i, peak: +m.input_tp };
}
async function make({ song, from, sound }) {
  const { record, levelSound } = await import(pathToFileURL(path.join(KIT, 'src/core/recording.js'))), { WAV_RATE } = await import(pathToFileURL(path.join(KIT, 'src/core/play.js'))), { wav } = await import(pathToFileURL(path.join(KIT, 'src/core/wav.js')));
  const raw = await feed(['-i', from, '-ac', '1', '-ar', String(RATE), '-f', 'f32le', '-']), pcm = new Float32Array(raw.buffer.slice(raw.byteOffset, raw.byteOffset + raw.length));
  const heard = Buffer.from(wav(levelSound(record(pcm, RATE, sound)), WAV_RATE)), tmp = path.join(os.tmpdir(), `atari-${process.pid}-${song.slug}.wav`), to = path.join(OUT, song.slug, path.basename(from));
  try {
    fs.writeFileSync(tmp, heard); const { loud, peak } = await loudness(tmp); fs.mkdirSync(path.dirname(to), { recursive: true });
    await feed(['-i', tmp, '-af', `volume=${Math.min(LOUD - loud, PEAK - peak).toFixed(2)}dB`, '-ar', '32000', '-ac', '1', '-c:a', 'libmp3lame', '-b:a', '64k',
      '-metadata', `title=${song.title} (Through the Atari)`, '-metadata', 'artist=RetroVerse Studios', '-metadata', 'album=Third Voice: Through the Atari', '-metadata', `genre=${song.genre}`,
      '-metadata', 'comment=The Third Voice song as an Atari 2600 can play a recording: 16 levels of volume. Made with a model of its sound chip. CC BY-NC-SA 4.0, https://third-voice.retroverse.studio/', to]);
  } finally { fs.rmSync(tmp, { force: true }); }
  return { file: `${song.slug}/${path.basename(from)}`, seconds: Math.round(pcm.length / RATE), bytes: fs.statSync(to).size };
}

if (!isMainThread) { parentPort.on('message', async (job) => { try { parentPort.postMessage({ done: await make(job) }); } catch (e) { parentPort.postMessage({ error: e.message }); } }); }
else {
  const args = process.argv.slice(2), check = args.includes('--check'), i = args.indexOf('--sound'), usual = i < 0 ? 'band' : args[i + 1], only = args.filter((x, k) => !x.startsWith('--') && (i < 0 || k !== i + 1));
  const { VERSIONS } = await import(pathToFileURL(path.join(KIT, 'src/core/recording.js'))).catch(() => { console.error(`Song to Atari is not at ${KIT}`); process.exit(1); });
  const live = JSON.parse(fs.readFileSync(path.join(ROOT, 'songs.json'), 'utf8')).filter((s) => ['on game page', 'in album'].includes(s.stage)), old = fs.existsSync(LIST) ? JSON.parse(fs.readFileSync(LIST, 'utf8')) : {};
  for (const s of only) if (!live.some((x) => x.slug === s)) { console.error(`No released song called ${s}`); process.exit(1); }
  const jobs = [], list = {};
  for (const song of live) {
    // The name comes from the title, as everywhere else: an older song can be left in the folder
    const name = song.title.toLowerCase().replaceAll("'", '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') + '.mp3', from = path.join(ROOT, 'songs', song.slug, name);
    if (!fs.existsSync(from)) { console.error(`${song.slug}: no songs/${song.slug}/${name}`); process.exit(1); }
    const was = old[song.slug], picked = i >= 0 && (!only.length || only.includes(song.slug)) ? usual : song.atari ?? was?.sound ?? usual; if (!VERSIONS[picked]) { console.error(`${song.slug}: no sound called ${picked}`); process.exit(1); }
    const made = createHash('sha256').update(fs.readFileSync(from)).update(JSON.stringify(VERSIONS[picked])).digest('hex').slice(0, 16);
    if (was?.made === made && fs.existsSync(path.join(OUT, was.file))) list[song.slug] = was;
    else if (only.length && !only.includes(song.slug)) { if (was) list[song.slug] = was; } else jobs.push({ song, from, sound: picked, made });
  }
  if (check) { console.log(jobs.length ? `${jobs.length} to make: ${jobs.map((j) => j.song.slug).join(', ')}` : `ok: all ${live.length} songs have their Atari version`); process.exit(jobs.length ? 1 : 0); }
  let failed = 0, done = 0; const total = jobs.length;
  await Promise.all(Array.from({ length: Math.min(total, Math.max(1, Math.min(6, os.cpus().length - 2))) }, async () => {
    const w = new Worker(fileURLToPath(import.meta.url), { workerData: {} });
    for (let job; (job = jobs.shift());) {
      const r = await new Promise((yes) => { w.once('message', yes); w.postMessage({ song: job.song, from: job.from, sound: job.sound }); });
      if (r.error) { failed++; console.error(`${job.song.slug}: ${r.error}`); } else { list[job.song.slug] = { ...r.done, sound: job.sound, version: job.song.version, made: job.made }; console.log(`${++done}/${total} ${r.done.file}`); }
    }
    await w.terminate();
  }));
  fs.mkdirSync(OUT, { recursive: true });
  for (const slug of fs.readdirSync(OUT)) for (const f of slug === 'atari.json' || slug.startsWith('.') ? [] : fs.readdirSync(path.join(OUT, slug))) if (!f.startsWith('._') && list[slug] && list[slug].file !== `${slug}/${f}`) fs.rmSync(path.join(OUT, slug, f));
  fs.writeFileSync(LIST, JSON.stringify(Object.fromEntries(live.filter((s) => list[s.slug]).map((s) => [s.slug, list[s.slug]])), null, 1) + '\n');
  const all = Object.values(list); console.log(`${all.length} songs, ${Math.round(all.reduce((a, x) => a + x.bytes, 0) / 1e6)} MB`); process.exit(failed ? 1 : 0);
}
