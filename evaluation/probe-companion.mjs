// Invoked by probe_components.py with an unmodified TypeScript Git blob.
import { pathToFileURL } from 'node:url';

const { MishaLipSyncController } = await import(pathToFileURL(process.argv[2]).href);
let clockMs = 0;
Object.defineProperty(globalThis, 'performance', {value: {now: () => clockMs}});
const observations = [];
for (const hz of [30, 60, 120]) {
  const controller = new MishaLipSyncController();
  clockMs = 0;
  controller.start('Misha is ready.', null);
  let peak = 0;
  let atStop = 0;
  for (let frame = 1; frame <= hz; frame++) {
    clockMs = frame * 1000 / hz;
    atStop = Math.max(...Object.values(controller.update(1 / hz)));
    peak = Math.max(peak, atStop);
  }
  controller.stop();
  let closed = false;
  for (let frame = 1; frame <= hz; frame++) {
    clockMs = 1000 + frame * 1000 / hz;
    const weights = controller.update(1 / hz);
    if (Object.values(weights).every(x => x === 0)) {
      observations.push({hz, peak, atStop, framesToRest: frame, restMs: frame * 1000 / hz});
      closed = true;
      break;
    }
  }
  if (!closed) throw new Error('Mouth weights remained active after the observation window');
  controller.dispose();
}
console.log(JSON.stringify(observations));
