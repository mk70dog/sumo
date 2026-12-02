# v341 -> v342:①「ファイルに書き出す」が iPad で名前だけのテキストになるのを直す(navigator.share に title を渡さない)。
# ②画面の欄を作る包み(bashoHTML など)で起きたエラーを「不具合の報告」(sysLog)にも残す。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=341;\nconst SAVE='sumoManager341',SAVE340", "const APPV=342;\nconst SAVE='sumoManager342',SAVE341='sumoManager341',SAVE340")
rep('[SAVE340,SAVE339', '[SAVE341,SAVE340,SAVE339')
rep('<title>Grand Sumo Manager v341', '<title>Grand Sumo Manager v342')
# ① 題名を渡すと「"ファイル"に保存」が題名の文字を保存してしまう(iPadOS)
rep('navigator.share({files:[file],title:name})', 'navigator.share({files:[file]})')
# ② console.error だけだったところ(5 か所)
rep('catch(e){console.error(e);return h;}', "catch(e){console.error(e);try{sysLog('エラー','画面の欄:'+(e&&e.stack||e));}catch(z){}return h;}", 5)
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
