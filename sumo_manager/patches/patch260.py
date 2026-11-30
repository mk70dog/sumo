# v256 -> v257:今場所の目標を、数字ではなくことばでほのめかす(ダルマさん「目標のボタンにごほうびはちょっとゲームっぽい?」→ 案 B →「実施」)。
#   親方のひとりごとに、並んだ目標に合わせたことば(むずかしい目標とやさしい目標の見返りの違い)を足す。
#   続けて果たしているとき(omH().mokS が 2 以上)は、おかみさん・後援会長(いなければ部屋付き親方やマネージャー)のひとことを下に出す。
#   言い回しは場所ごとに変わる(G.bnum で選ぶ)。数字は出さない(果たしたあとの知らせの数字は v255 のまま)。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=256;\nconst SAVE='sumoManager256',SAVE255", "const APPV=257;\nconst SAVE='sumoManager257',SAVE256='sumoManager256',SAVE255")
rep('[SAVE255,SAVE254', '[SAVE256,SAVE255,SAVE254')
rep('<title>Grand Sumo Manager v256', '<title>Grand Sumo Manager v257')
js = r'''<script>/* v257 今場所の目標をことばでほのめかす */
(function(){
const pk=(L,k)=>L[((G.bnum||0)+(k||0))%L.length];
const nmOf=g=>{const r=g.rid!=null?G.R[g.rid]:null;return r?r.n:'';};
const HINT={
 yu:g=>pk(['{n}に'+'{d}優勝か……簡単ではないが、取れば部屋の名も上がる。後援会もさぞ喜ぶだろう。','{n}が{d}で優勝すれば、祝いの電話が鳴りやまんだろうな。狙ってみる価値はある。']),
 up:g=>pk(['{n}を{d}に上げられれば、大きな一歩だ。祝いの席も増えるだろう。','{n}が{d}に上がれば、後援会の人たちの目の色も変わる。']),
 kk1:g=>pk(['{n}の勝ち越しは、確実に取りたいところだ。','{n}に勝ち越しを。地味だが、こういう積み重ねが信用になる。']),
 kkN:g=>pk(['部屋そろって勝ち越せば、後援会の人たちも顔がほころぶ。','みんなで白星を重ねられれば、部屋の空気もよくなる。']),
 shin:g=>pk(['新弟子を迎えれば、部屋に活気が出る。','新しい顔が入れば、地元の人たちも気にかけてくれる。']),
 zero:g=>pk(['けが人を出さないのも大事な仕事だ。ただ、それで褒めてくれる人は少ないがな。','無理をさせずに場所を終えるのも親方の腕だ。もっとも、それで評判が大きく上がることはない。'])};
function fill(t,g){const r=g.rid!=null?G.R[g.rid]:null;return t.replace(/\{n\}/g,nmOf(g)).replace(/\{d\}/g,g.d!=null&&typeof DN!=='undefined'?(g.k==='up'?(DN[g.d-1]||''):(DN[g.d]||'')):'');}
function hints(M){const o=M.opts||[];const out=[];const h=o.find(g=>g.lv==='h'),e=o.find(g=>g.lv==='e');const f=h||o[0];
 if(f&&HINT[f.k])out.push(fill(HINT[f.k](f),f));if(e&&e!==f&&HINT[e.k])out.push(fill(HINT[e.k](e),e));return out.join('');}
const d0=EVT.mok.d;EVT.mok.d=function(e){let t=d0.apply(this,arguments);try{const M=omH().mok;if(M)t=t.replace('果たせば評判と後援会が増える(むずかしいほど大きい)。','').replace('今場所は、どれを目指そうか。','今場所は、どれを目指そうか。'+hints(M));}catch(z){}return t;};
function who(kai){if(kai){return '後援会長';}if(G.okami)return 'おかみさん';const co=(G.staff||[]).find(s=>s.role==='co'&&s.myo);if(co)return co.myo+'親方';return 'マネージャー';}
function streakLine(sk){
 if(sk>=5)return [who(1),pk([''+sk+' 場所続けてとは大したものだ。今度の場所も楽しみにしていますよ。','親方の狙いはもう外れないと、会員の間で噂になっていますよ。今場所も期待しています。'])];
 if(sk>=3)return [who(1),pk(['このところ毎場所、親方の狙いが当たりますな。会員の間でも評判ですよ。','続けて結果を出す部屋は、応援のしがいがあります。会員も増えてきましたよ。'])];
 return [who(0),pk(['この前の場所も、親方の言ったとおりになりましたね。','前の場所はうまくいきましたね。この調子が続くといいですね。'])];}
const eh=evHead;evHead=function(e,E){let h=eh.apply(this,arguments);try{if(e&&e.k==='mok'){const sk=omH().mokS||0;if(sk>=2){const L=streakLine(sk);h+='<div class="sdq mosk">'+esc(L[0])+'「'+esc(L[1])+'」</div>';}}}catch(z){}return h;};
})();
</script>
<style>/* v257 */.ev .sdq.mosk{margin-top:6px;opacity:.92}</style>
'''
rep('</body>\n</html>', js + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
