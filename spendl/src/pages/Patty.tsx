import { useEffect, useState } from 'react';
import { Bot, History, Paperclip, Plus, Send, Sparkles, Trash2, X, RotateCcw } from 'lucide-react';
import { pattyApi } from '../api';
import { msg } from '../api/client';
import { Button, Card, IconButton, Spinner } from '../components/UI';
import { PageTitle } from '../components/Page';
import { useToast } from '../components/Toast';

const prompts = [
  'Where did I spend the most this month?',
  'Am I on track with my budget?',
  'Analyze my spending habits.',
  'How much income have I recorded?',
];

export default function Patty() {
  const [convos, setConvos] = useState<any[]>([]);
  const [active, setActive] = useState<string | null>(null);
  const [messages, setMessages] = useState<any[]>([]);
  const [text, setText] = useState('');
  const [file, setFile] = useState<File | null>(null);
  const [busy, setBusy] = useState(false);
  const [loading, setLoading] = useState(true);
  const toast = useToast();

  const loadConversations = async () => {
    setLoading(true);
    try {
      const r = await pattyApi.conversations();
      const list = Array.isArray(r.data) ? r.data : [];
      setConvos(list);
      if (active && list.some((x) => x.id === active)) return;
      setActive(list[0]?.id ?? null);
    } catch (e) {
      toast(msg(e), 'error');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { loadConversations(); }, []);

  useEffect(() => {
    if (!active) {
      setMessages([]);
      return;
    }
    let cancelled = false;
    pattyApi.messages(active)
      .then((r) => { if (!cancelled) setMessages(r.data?.messages ?? []); })
      .catch((e) => { if (!cancelled) toast(msg(e), 'error'); });
    return () => { cancelled = true; };
  }, [active]);

  const newChat = async () => {
    try {
      const r = await pattyApi.createConversation();
      setConvos((c) => [r.data, ...c]);
      setActive(r.data.id);
      setMessages([]);
    } catch (e) { toast(msg(e), 'error'); }
  };

  const send = async () => {
    const content = text.trim();
    if ((!content && !file) || busy) return;
    setBusy(true);
    try {
      const r = await pattyApi.send(active, content || `Please review this attachment: ${file?.name}`, file);
      const conversationId = r.data.conversation_id as string;
      const assistant = r.data.message;
      const userMessage = { id: `local-${Date.now()}`, role: 'user', content: content || `Attachment: ${file?.name}` };
      setActive(conversationId);
      setMessages((m) => [...m, userMessage, assistant]);
      setText('');
      setFile(null);
      setConvos((c) => {
        const existing = c.find((x) => x.id === conversationId);
        if (!existing) return [{ id: conversationId, title: content.slice(0, 60) || 'New conversation' }, ...c];
        return c;
      });
    } catch (e) { toast(msg(e), 'error'); }
    finally { setBusy(false); }
  };

  const clearChat = async () => {
    if (!active || !confirm('Clear all messages in this conversation?')) return;
    try { await pattyApi.clear(active); setMessages([]); toast('Conversation cleared.'); }
    catch (e) { toast(msg(e), 'error'); }
  };

  const deleteChat = async () => {
    if (!active || !confirm('Delete this conversation?')) return;
    try {
      await pattyApi.remove(active);
      const next = convos.filter((x) => x.id !== active);
      setConvos(next); setActive(next[0]?.id ?? null); setMessages([]);
      toast('Conversation deleted.');
    } catch (e) { toast(msg(e), 'error'); }
  };

  return <div className="page patty-page">
    <PageTitle title="Patty AI" subtitle="Your financial co-pilot, grounded in your SpendL data." />
    <div className="patty-workspace">
      <Card className="patty-sidebar">
        <Button onClick={newChat}><Plus size={17}/>New chat</Button>
        <div className="patty-side-label"><History size={14}/>RECENT</div>
        {loading ? <Spinner/> : convos.map((c) => <button key={c.id} className={active === c.id ? 'active' : ''} onClick={() => setActive(c.id)}><Bot size={16}/><span>{c.title || 'New conversation'}</span></button>)}
        {!loading && !convos.length && <p className="muted">Start a conversation to build your Patty history.</p>}
      </Card>

      <section className="patty-chat">
        <div className="patty-chat-head">
          <div className="patty-brand"><div className="patty-mark"><Sparkles size={18}/></div><div><strong>Patty</strong><span>SpendL intelligence</span></div></div>
          <div className="patty-head-actions"><span className="online"><i/>Online</span>{active && <><IconButton title="Clear conversation" onClick={clearChat}><RotateCcw size={16}/></IconButton><IconButton title="Delete conversation" onClick={deleteChat}><Trash2 size={16}/></IconButton></>}</div>
        </div>

        <div className="patty-messages">
          {!messages.length ? <div className="patty-welcome"><div className="patty-mark hero"><Sparkles size={28}/></div><span className="eyebrow">YOUR FINANCIAL CO-PILOT</span><h2>How can I help with<br/><em>your finances?</em></h2><p>Ask questions about spending, budgets, trends or everyday money decisions.</p><div className="prompt-grid">{prompts.map((p) => <button key={p} onClick={() => setText(p)}>{p}<Send size={14}/></button>)}</div></div>
            : messages.map((m, i) => <div key={m.id ?? i} className={`message ${m.role === 'user' ? 'user' : 'ai'}`}><div className="message-avatar">{m.role === 'user' ? 'U' : <Sparkles size={14}/>}</div><div className="message-body"><span>{m.role === 'user' ? 'You' : 'Patty'}</span><div>{m.content}</div></div></div>)}
          {busy && <div className="message ai"><div className="message-avatar"><Sparkles size={14}/></div><div className="typing"><i/><i/><i/></div></div>}
        </div>

        <div className="composer-wrap">
          {file && <div className="attachment"><Paperclip size={14}/>{file.name}<button onClick={() => setFile(null)}><X size={14}/></button></div>}
          <div className="composer"><label title="Attach a file"><Paperclip size={18}/><input type="file" accept="image/*,.pdf" onChange={(e) => setFile(e.target.files?.[0] || null)}/></label><textarea value={text} onChange={(e) => setText(e.target.value)} onKeyDown={(e) => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); send(); } }} placeholder="Ask Patty anything…" rows={1}/><button className="send-btn" onClick={send} disabled={busy || (!active && !text.trim() && !file)}><Send size={18}/></button></div>
          <small>Patty uses your SpendL account context. Never share sensitive credentials.</small>
        </div>
      </section>
    </div>
  </div>;
}
