# 依頼書の第 n 回の文だけを取り出す。usage: python3 tools/gemround.py docs/gemini_age373.txt 1
import sys
s = open(sys.argv[1], encoding='utf-8').read(); n = int(sys.argv[2])
i = s.index('第%d回(' % n); i = s.index('\n', s.index('\n', i) + 1) + 1
j = s.find('==============================\n第%d回(' % (n + 1), i)
print(s[i:j if j > 0 else len(s)].strip())
