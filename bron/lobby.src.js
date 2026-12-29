/* De verbinding voor de wachtkamer. Alleen wie de groepscode heeft komt in hetzelfde kanaal; er wordt niets bewaard. */
import { RealtimeClient } from '@supabase/realtime-js';
import qrcode from 'qrcode-generator';

export function connect({ url, key, code, id, onMembers, onStatus }) {
  const client = new RealtimeClient(`${url.replace(/^http/, 'ws')}/realtime/v1`, { params: { apikey: key } });
  const channel = client.channel(`halve-minuut-${code}`, { config: { presence: { key: id } } });
  let own = null, joined = false, closed = false, silent = false, check = 0;
  const send = () => { if (joined && own && !closed) void channel.track(own).catch(() => {}); };
  const members = () => Object.values(channel.presenceState()).map((list) => list.at(-1)).filter((x) => x && typeof x.id === 'string');
  channel.on('presence', { event: 'sync' }, () => {
    if (closed || silent) return;
    const list = members();
    onMembers(list);
    // Na een onderbreking kan de eigen aanmelding zijn verdwenen.
    clearTimeout(check);
    if (own && !list.some((x) => x.id === id)) check = setTimeout(send, 1500);
  });
  channel.subscribe((status) => {
    if (closed || silent) return;
    joined = status === 'SUBSCRIBED';
    onStatus(joined ? 'aan' : 'uit');
    send();
  });
  const close = () => { closed = true; clearTimeout(check); void client.removeChannel(channel).catch(() => {}); client.disconnect(); };
  return {
    publish(payload) { own = payload; send(); },
    alive: () => joined && client.isConnected(),
    close,
    /** Nog één laatste bericht, daarna weg. */
    leave(payload) { silent = true; own = payload; send(); setTimeout(close, 700); },
  };
}

export function qr(text) {
  const code = qrcode(0, 'M');
  code.addData(text);
  code.make();
  return code.createDataURL(8, 16);
}
