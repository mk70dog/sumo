/* v226:幕下以下の力士の顔 76 枚を足す(ダルマさんが Gemini で作った架空の人物。依頼書 gemini_makushita100.txt の 20 枚・80 人から、後ろ姿の 4 人を除いた)。
 ざんばら 26 枚(今の 4 枚とあわせて 30)、ちょんまげ 50 枚(今の 4 枚とあわせて 54)。力士ごとに id で固定。
 ざんばら → ちょんまげで別の顔に替わる(同じ人の 2 枚がないため)。外国出身・関取は今のまま。 */
(function(){const X=__FACE3__;FACE.zb=FACE.zb.concat(X.zbx);FACE.cm=FACE.cm.concat(X.cmx);})();
genPic=function(r){if(!r)return null;const id=r.id||0;if(r.fr){const j=frIdx(r);return inZB(r)?FACE.frz[j]:r.d<=1?FACE.frs[j]:FACE.fr[j];}
 if(inZB(r))return FACE.zb[id%FACE.zb.length];if(r.d<=1)return FACE.sk[id%4];return FACE.cm[(id*7)%FACE.cm.length];};
