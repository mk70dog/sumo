/* v225:外国出身の力士の絵を 2 組足す(ダルマさんが Gemini で作った v224 の外国出身 4 人の別版)。
 ざんばら版(入門すぐ)と白い稽古まわし版(関取)。同じ 4 人なので、入門 → 髷 → 関取で顔は変わらない。
 外国出身の力士もざんばらの期間(入門から 5〜9 場所。推定)と「初めての髷」の場面を持つ。 */
Object.assign(FACE,__FACE2__);
inZB=function(r){return !!r&&!r.ret&&r.d>=2&&(((r.join||1)>1)||!!r.joinReal)&&(G.bnum-(r.join==null?G.bnum:r.join))<zbNeed(r);};
genPic=function(r){if(!r)return null;const i=(r.id||0)%4;if(r.fr){const j=frIdx(r);return inZB(r)?FACE.frz[j]:r.d<=1?FACE.frs[j]:FACE.fr[j];}if(inZB(r))return FACE.zb[i];if(r.d<=1)return FACE.sk[i];return FACE.cm[i];};
